"""Protocol walkthrough replaying the audited Kavanagh 2020 method seed."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from research_flow.cli import (
    attach,
    export_method,
    initialize,
    review,
    status,
    submit,
)


def run_walkthrough(out_dir: Path | str) -> None:
    """Replay triage -> source -> reading -> target -> reproduction (REPAIR->PASS) -> memory."""
    example_dir = Path(__file__).resolve().parent
    job_dir = Path(out_dir)
    domain_config = REPO_ROOT / "domains" / "black-hole-environment.json"

    initialize(
        job_dir,
        "Kavanagh_2020",
        "emri",
        domain_config=domain_config,
    )

    handoff_file = example_dir / "handoff_reproduction.json"
    auditor_pass = job_dir / "_auditor_pass.json"
    researcher_pass = example_dir / "review_pass_example.json"

    stage_files = {
        "triage": [("literature_card", example_dir / "literature_card.md")],
        "source": [("source_map", example_dir / "source_map.md")],
        "reading": [("focused_note", example_dir / "focused_note.md")],
        "target": [("target_spec", example_dir / "target_spec.md")],
        "reproduction": [
            ("attempt_report", example_dir / "attempt_report.md"),
            ("validation_report", example_dir / "validation_report.md"),
        ],
        "memory": [("method_card", example_dir / "method_card.json")],
    }

    for stage in ["triage", "source", "reading", "target"]:
        for kind, artifact in stage_files[stage]:
            attach(job_dir, stage, kind, artifact)
        submit(job_dir, stage, handoff_file)
        if stage == "target":
            review(job_dir, stage, researcher_pass)
        else:
            auditor_pass.write_text(
                json.dumps(
                    {
                        "decision": "PASS",
                        "reviewer": "strong-model-auditor",
                        "reviewer_role": "model_auditor",
                        "reason": f"Audited {stage} evidence against primary source.",
                        "checks": [{"name": f"{stage} evidence verified", "passed": True}],
                        "human_approval": False,
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
            review(job_dir, stage, auditor_pass)

    # Reproduction: demonstrate a REPAIR -> PASS cycle
    for kind, artifact in stage_files["reproduction"]:
        attach(job_dir, "reproduction", kind, artifact)
    submit(job_dir, "reproduction", handoff_file)
    review(job_dir, "reproduction", example_dir / "review_repair_example.json")

    for kind, artifact in stage_files["reproduction"]:
        attach(job_dir, "reproduction", kind, artifact)
    submit(job_dir, "reproduction", handoff_file)
    review(job_dir, "reproduction", researcher_pass)

    # Memory promotion + Skill export
    for kind, artifact in stage_files["memory"]:
        attach(job_dir, "memory", kind, artifact)
    submit(job_dir, "memory", handoff_file)
    review(job_dir, "memory", researcher_pass)

    if auditor_pass.exists():
        auditor_pass.unlink()

    print("=== Final Job Status ===")
    print(json.dumps(status(job_dir), ensure_ascii=False, indent=2))
    print("\n=== Exported Skill Markdown ===")
    print(export_method(job_dir))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    run_walkthrough(parser.parse_args().out)
