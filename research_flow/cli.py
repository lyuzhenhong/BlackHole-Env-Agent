"""Local workflow bookkeeping for evidence-gated theoretical physics research."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
from typing import Any, Iterator
import uuid

STAGES: list[str] = [
    "triage",
    "source",
    "reading",
    "target",
    "reproduction",
    "memory",
]

REQUIRED: dict[str, list[str]] = {
    "triage": ["literature_card"],
    "source": ["source_map"],
    "reading": ["focused_note"],
    "target": ["target_spec"],
    "reproduction": ["attempt_report", "validation_report"],
    "memory": ["method_card"],
}

HANDOFF_FIELDS: list[str] = [
    "sources_read",
    "commands",
    "verified_claims",
    "open_questions",
    "next_action",
]

METHOD_CARD_KEYS: tuple[str, ...] = (
    "method",
    "validated_domain",
    "assumptions",
    "units",
    "failure_modes",
    "provenance_refs",
)

THEME_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def write_text_atomic(path: Path | str, content: str) -> None:
    """Atomically write UTF-8 text to disk via a sibling temporary file."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = target.with_name(f".{target.name}.{uuid.uuid4().hex[:8]}.tmp")
    temp.write_text(content, encoding="utf-8")
    temp.replace(target)


def write_json(path: Path | str, value: Any) -> None:
    """Atomically serialize JSON with stable indentation."""
    write_text_atomic(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sha(path: Path | str) -> str:
    """Compute the SHA-256 hex digest of a file."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def now() -> str:
    """Return the current UTC timestamp in ISO-8601 format."""
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def locked(job: Path | str) -> Iterator[None]:
    """Acquire an exclusive per-job writer lock."""
    job_dir = Path(job)
    lock_file = job_dir / ".writer.lock"
    try:
        fd = os.open(lock_file, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError as exc:
        raise ValueError(
            "A writer lock exists; do not edit this paper concurrently."
        ) from exc
    try:
        os.close(fd)
        yield
    finally:
        if lock_file.exists():
            lock_file.unlink()


def load(job: Path | str) -> dict[str, Any]:
    """Load a job's state.json."""
    return json.loads((Path(job) / "state.json").read_text(encoding="utf-8"))


def save(job: Path | str, state: dict[str, Any], event: dict[str, Any]) -> None:
    """Append an audit event and persist state.json atomically."""
    state["events"].append({"time_utc": now(), **event})
    write_json(Path(job) / "state.json", state)


def active(state: dict[str, Any]) -> str | None:
    """Return the first stage not yet accepted, or None if all stages passed."""
    return next(
        (stage for stage in STAGES if state["stages"][stage]["status"] != "accepted"),
        None,
    )


def ensure_current(state: dict[str, Any], stage: str) -> None:
    """Ensure operations target only the active stage."""
    current = active(state)
    if current != stage:
        raise ValueError(f"Current stage is {current}; cannot operate on {stage}.")


def integrity(job: Path | str, state: dict[str, Any]) -> list[str]:
    """Verify every registered evidence artifact exists inside job and matches SHA-256."""
    failed: list[str] = []
    job_root = Path(job).resolve()
    for stage, data in state["stages"].items():
        for artifact in data["artifacts"].values():
            artifact_path = (job_root / artifact["path"]).resolve()
            if (
                not artifact_path.is_relative_to(job_root)
                or not artifact_path.is_file()
                or sha(artifact_path) != artifact["sha256"]
            ):
                failed.append(f"{stage}:{artifact['kind']}")
    return failed


def _load_domain_config(
    domain_config: Path | str, theme: str, explicit_domain: str | None
) -> tuple[str, str | None]:
    """Validate theme against a domain JSON configuration file."""
    config_path = Path(domain_config)
    if not config_path.is_file():
        raise ValueError(f"Domain config does not exist: {config_path}")
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if not isinstance(config, dict) or not isinstance(config.get("themes"), dict):
        raise ValueError("Domain config must define a 'themes' mapping.")
    themes = config["themes"]
    if theme not in themes:
        allowed = ", ".join(sorted(themes))
        raise ValueError(
            f"Unknown theme '{theme}' for domain config (expected one of: {allowed})."
        )
    theme_entry = themes[theme]
    skill_path = (
        theme_entry.get("skill_path") if isinstance(theme_entry, dict) else None
    )
    resolved_domain = explicit_domain or str(config.get("domain") or "").strip() or "custom"
    return resolved_domain, skill_path


def initialize(
    job: Path | str,
    paper: str,
    theme: str,
    domain: str | None = None,
    domain_config: Path | str | None = None,
) -> dict[str, Any]:
    """Initialize a new paper workflow job directory."""
    if not isinstance(paper, str) or not paper.strip():
        raise ValueError("Paper identifier must be a non-empty string.")
    if not isinstance(theme, str) or not THEME_SLUG_RE.fullmatch(theme):
        raise ValueError(
            "Theme must be a lowercase slug matching ^[a-z0-9][a-z0-9_-]*$."
        )

    target_skill_path: str | None = None
    if domain_config is not None:
        resolved_domain, target_skill_path = _load_domain_config(
            domain_config, theme, domain
        )
    else:
        resolved_domain = (domain or "black-hole-environment").strip()
        if not resolved_domain:
            raise ValueError("Domain name must be non-empty.")

    job_dir = Path(job)
    if job_dir.exists():
        raise ValueError("Choose a new job directory.")
    job_dir.mkdir(parents=True)
    (job_dir / "evidence").mkdir()

    state: dict[str, Any] = {
        "version": "0.3.0",
        "paper": paper,
        "domain": resolved_domain,
        "theme": theme,
        "target_skill_path": target_skill_path,
        "stages": {
            stage: {
                "status": "pending",
                "artifacts": {},
                "handoff": None,
                "reviews": [],
            }
            for stage in STAGES
        },
        "events": [],
    }
    save(
        job_dir,
        state,
        {
            "action": "init",
            "paper": paper,
            "domain": resolved_domain,
            "theme": theme,
        },
    )
    return state


def _validate_method_card(card: Any) -> None:
    """Ensure a method_card JSON payload contains all required fields."""
    if not isinstance(card, dict):
        raise ValueError("Method card must be a JSON object.")
    if any(not card.get(key) for key in METHOD_CARD_KEYS):
        raise ValueError(
            "Method card must record domain, assumptions, units, failure modes and provenance."
        )


def attach(
    job: Path | str, stage: str, kind: str, path: Path | str
) -> dict[str, Any]:
    """Copy and register a stage evidence artifact inside the job directory."""
    if stage not in REQUIRED or kind not in REQUIRED[stage]:
        raise ValueError("Artifact kind is not part of this stage schema.")
    source = Path(path)
    if not source.is_file():
        raise ValueError("Artifact file does not exist.")

    with locked(job):
        state = load(job)
        ensure_current(state, stage)
        data = state["stages"][stage]
        if data["status"] == "awaiting_review":
            raise ValueError("Review the current handoff before replacing artifacts.")
        if kind == "method_card":
            card = json.loads(source.read_text(encoding="utf-8"))
            _validate_method_card(card)

        name = f"{stage}-{kind}-{uuid.uuid4().hex[:8]}{source.suffix}"
        target = Path(job) / "evidence" / name
        shutil.copyfile(source, target)
        artifact = {
            "kind": kind,
            "path": f"evidence/{name}",
            "sha256": sha(target),
        }
        data["artifacts"][kind] = artifact
        data["handoff"] = None
        data["status"] = "working"
        save(
            job,
            state,
            {
                "action": "attach",
                "stage": stage,
                "kind": kind,
                "sha256": artifact["sha256"],
            },
        )
        return state


def submit(job: Path | str, stage: str, packet_path: Path | str) -> dict[str, Any]:
    """Submit a handoff packet for the active stage after checking evidence integrity."""
    packet = json.loads(Path(packet_path).read_text(encoding="utf-8"))
    if any(key not in packet for key in HANDOFF_FIELDS):
        raise ValueError("Incomplete handoff schema.")
    if (
        any(not isinstance(packet[key], list) for key in HANDOFF_FIELDS[:-1])
        or not isinstance(packet["next_action"], str)
        or not packet["next_action"].strip()
    ):
        raise ValueError("Handoff requires lists and a nonempty next_action string.")
    if not packet["sources_read"]:
        raise ValueError("Name the primary sources or evidence actually inspected.")

    with locked(job):
        state = load(job)
        ensure_current(state, stage)
        data = state["stages"][stage]
        if data["status"] not in ["working", "repair", "blocked"]:
            raise ValueError("No new work is available to submit.")
        missing = set(REQUIRED[stage]) - set(data["artifacts"])
        if missing:
            raise ValueError("Missing stage evidence: " + ",".join(sorted(missing)))
        failures = integrity(job, state)
        if failures:
            raise ValueError("Changed/missing evidence: " + ",".join(failures))
        if (
            stage == "source"
            and packet.get("requires_visual")
            and packet.get("visual_status") != "inspected"
        ):
            raise ValueError(
                "Essential visual evidence is pending; source stage cannot be submitted as complete."
            )
        data["handoff"] = packet
        data["status"] = "awaiting_review"
        save(
            job,
            state,
            {
                "action": "submit",
                "stage": stage,
                "handoff": packet,
                "evidence_versions": {
                    key: val["sha256"] for key, val in data["artifacts"].items()
                },
            },
        )
        return state


def review(job: Path | str, stage: str, review_path: Path | str) -> dict[str, Any]:
    """Record a PASS, REPAIR, or BLOCKED decision for a submitted stage."""
    record = json.loads(Path(review_path).read_text(encoding="utf-8"))
    decision = record.get("decision")
    if decision not in ["PASS", "REPAIR", "BLOCKED"]:
        raise ValueError("Decision must be PASS, REPAIR or BLOCKED.")
    if (
        not record.get("reviewer")
        or record.get("reviewer_role") not in ["model_auditor", "researcher"]
        or not record.get("reason")
    ):
        raise ValueError("Review needs reviewer, reviewer_role and reason.")

    if decision == "PASS":
        checks = record.get("checks")
        if (
            not isinstance(checks, list)
            or not checks
            or any(
                not isinstance(item, dict)
                or not item.get("name")
                or item.get("passed") is not True
                for item in checks
            )
        ):
            raise ValueError("PASS requires named checks explicitly marked passed.")

    if (
        decision == "PASS"
        and stage in ["target", "memory"]
        and (
            record["reviewer_role"] != "researcher"
            or record.get("human_approval") is not True
        )
    ):
        raise ValueError(
            "Target selection and method promotion require a recorded researcher decision."
        )

    with locked(job):
        state = load(job)
        ensure_current(state, stage)
        data = state["stages"][stage]
        if data["status"] != "awaiting_review":
            raise ValueError("Submit stage evidence before reviewing it.")
        failures = integrity(job, state)
        if decision == "PASS" and failures:
            raise ValueError("Cannot accept changed/missing evidence: " + ",".join(failures))

        data["reviews"].append(record)
        data["status"] = {
            "PASS": "accepted",
            "REPAIR": "repair",
            "BLOCKED": "blocked",
        }[decision]
        save(
            job,
            state,
            {
                "action": "review",
                "stage": stage,
                "decision": decision,
                "review_record": record,
                "evidence_versions": {
                    key: val["sha256"] for key, val in data["artifacts"].items()
                },
            },
        )
        return state


def _format_field_markdown(value: Any) -> str:
    """Format a scalar or list method-card field cleanly as Markdown."""
    if isinstance(value, list):
        return "\n".join(f"- {item}" for item in value)
    if isinstance(value, dict):
        return "\n".join(f"- **{k}:** {v}" for k, v in value.items())
    return str(value)


def export_method(job: Path | str, out_path: Path | str | None = None) -> str:
    """Render an accepted, integrity-verified method_card artifact to Skill Markdown."""
    job_dir = Path(job)
    state = load(job_dir)
    memory_stage = state["stages"]["memory"]
    if memory_stage["status"] != "accepted":
        raise ValueError(
            "Memory stage must be accepted before exporting a method card."
        )

    failures = integrity(job_dir, state)
    if failures:
        raise ValueError("Changed/missing evidence: " + ",".join(failures))

    pass_review = next(
        (
            rev
            for rev in reversed(memory_stage["reviews"])
            if rev.get("decision") == "PASS"
            and rev.get("reviewer_role") == "researcher"
            and rev.get("human_approval") is True
        ),
        None,
    )
    if pass_review is None:
        raise ValueError(
            "Memory stage lacks a researcher-approved PASS review record."
        )

    artifact = memory_stage["artifacts"].get("method_card")
    if not artifact:
        raise ValueError("Missing method_card artifact in memory stage.")

    card_path = (job_dir / artifact["path"]).resolve()
    card = json.loads(card_path.read_text(encoding="utf-8"))
    _validate_method_card(card)

    accept_event = next(
        (
            ev
            for ev in reversed(state.get("events", []))
            if ev.get("action") == "review"
            and ev.get("stage") == "memory"
            and ev.get("decision") == "PASS"
        ),
        None,
    )
    recorded_at = accept_event["time_utc"] if accept_event else "unknown"

    lines = [
        f"## Method Card: {card['method']}",
        "",
        f"- **Paper:** {state['paper']}",
        f"- **Domain / Theme:** {state.get('domain', 'unspecified')} / {state['theme']}",
    ]
    if state.get("target_skill_path"):
        lines.append(f"- **Target Skill:** `{state['target_skill_path']}`")
    lines.extend(
        [
            f"- **Artifact SHA-256:** `{artifact['sha256']}`",
            f"- **Accepted By:** {pass_review['reviewer']} ({pass_review['reviewer_role']})",
            f"- **Recorded At (UTC):** {recorded_at}",
            "",
            "### Validated Domain",
            "",
            _format_field_markdown(card["validated_domain"]),
            "",
            "### Assumptions",
            "",
            _format_field_markdown(card["assumptions"]),
            "",
            "### Units & Conventions",
            "",
            _format_field_markdown(card["units"]),
            "",
            "### Failure Modes",
            "",
            _format_field_markdown(card["failure_modes"]),
            "",
            "### Provenance References",
            "",
            _format_field_markdown(card["provenance_refs"]),
            "",
        ]
    )
    markdown = "\n".join(lines)
    if out_path is not None:
        write_text_atomic(out_path, markdown)
    return markdown


def status(job: Path | str) -> dict[str, Any]:
    """Return a machine-readable summary of job state and artifact integrity."""
    state = load(job)
    stage = active(state)
    return {
        "paper": state["paper"],
        "domain": state.get("domain", "black-hole-environment"),
        "theme": state["theme"],
        "target_skill_path": state.get("target_skill_path"),
        "current_stage": stage,
        "states": {key: val["status"] for key, val in state["stages"].items()},
        "next_required_artifacts": REQUIRED.get(stage, []) if stage else [],
        "integrity_failures": integrity(job, state),
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a new paper workflow job")
    p_init.add_argument("--job", required=True)
    p_init.add_argument("--paper", required=True)
    p_init.add_argument("--theme", required=True)
    p_init.add_argument("--domain", default=None)
    p_init.add_argument("--domain-config", default=None)

    p_status = sub.add_parser("status", help="Inspect current stage and integrity")
    p_status.add_argument("--job", required=True)

    p_attach = sub.add_parser("attach", help="Register a stage artifact")
    p_attach.add_argument("--job", required=True)
    p_attach.add_argument("--stage", choices=STAGES, required=True)
    p_attach.add_argument("--kind", required=True)
    p_attach.add_argument("--file", required=True)

    p_submit = sub.add_parser("submit", help="Submit a handoff packet for review")
    p_submit.add_argument("--job", required=True)
    p_submit.add_argument("--stage", choices=STAGES, required=True)
    p_submit.add_argument("--packet", required=True)

    p_review = sub.add_parser("review", help="Record an audit or researcher review")
    p_review.add_argument("--job", required=True)
    p_review.add_argument("--stage", choices=STAGES, required=True)
    p_review.add_argument("--record", required=True)

    p_export = sub.add_parser(
        "export-method",
        help="Render an accepted method_card artifact into Skill Markdown",
    )
    p_export.add_argument("--job", required=True)
    p_export.add_argument("--out", default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "export-method":
            markdown = export_method(args.job, args.out)
            if args.out:
                out_file = Path(args.out)
                print(
                    json.dumps(
                        {
                            "status": "OK",
                            "out": str(out_file),
                            "sha256": sha(out_file),
                        },
                        ensure_ascii=False,
                        indent=2,
                    )
                )
            else:
                print(markdown, end="")
            return 0

        if args.command == "init":
            initialize(
                args.job,
                args.paper,
                args.theme,
                domain=args.domain,
                domain_config=args.domain_config,
            )
        elif args.command == "attach":
            attach(args.job, args.stage, args.kind, args.file)
        elif args.command == "submit":
            submit(args.job, args.stage, args.packet)
        elif args.command == "review":
            review(args.job, args.stage, args.record)

        result = status(args.job)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 2 if result["integrity_failures"] else 0
    except (ValueError, OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(
            json.dumps(
                {"status": "ERROR", "message": str(exc)}, ensure_ascii=False
            ),
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
