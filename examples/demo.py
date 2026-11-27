"""Synthetic protocol demonstration. Does not run or certify scientific research."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_flow.cli import (
    REQUIRED,
    STAGES,
    attach,
    export_method,
    initialize,
    review,
    status,
    submit,
)


def demo(path: Path | str) -> None:
    """Run an end-to-end synthetic transition walkthrough."""
    job_dir = Path(path)
    initialize(job_dir, "PROTOCOL_DEMO_ONLY", "emri")
    fixture = job_dir / "fixtures"
    fixture.mkdir()

    handoff = fixture / "handoff.json"
    handoff.write_text(
        json.dumps(
            {
                "sources_read": ["synthetic fixture, not a scientific source"],
                "commands": [],
                "verified_claims": [],
                "open_questions": [
                    "Scientific content is not evaluated in this demo"
                ],
                "next_action": "Review protocol behavior",
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    for stage in STAGES:
        for kind in REQUIRED[stage]:
            artifact_file = fixture / f"{kind}.json"
            if kind == "method_card":
                content = {
                    field: "Synthetic example; scientific validation not performed"
                    for field in [
                        "method",
                        "validated_domain",
                        "assumptions",
                        "units",
                        "failure_modes",
                        "provenance_refs",
                    ]
                }
            else:
                content = {"demo": "Synthetic workflow fixture, no physics conclusion"}
            artifact_file.write_text(json.dumps(content, indent=2), encoding="utf-8")
            attach(job_dir, stage, kind, artifact_file)

        submit(job_dir, stage, handoff)
        human = stage in ["target", "memory"]
        record = fixture / f"{stage}-review.json"
        record.write_text(
            json.dumps(
                {
                    "decision": "PASS",
                    "reviewer": "SYNTHETIC DEMO REVIEWER",
                    "reviewer_role": "researcher" if human else "model_auditor",
                    "reason": (
                        "Demonstrate schema and state transitions only; "
                        "not actual scientific approval"
                    ),
                    "checks": [{"name": "Synthetic fixture attached", "passed": True}],
                    "human_approval": human,
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        review(job_dir, stage, record)

    result = status(job_dir)
    result["demo_notice"] = (
        "Synthetic transitions only; these PASS records are not scientific judgments."
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("\n--- Exported Method Card Preview ---")
    print(export_method(job_dir))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    demo(parser.parse_args().out)
