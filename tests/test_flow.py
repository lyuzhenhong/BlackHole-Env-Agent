"""Behavioral tests for the evidence-gated research workflow CLI."""

from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from research_flow.cli import (
    REQUIRED,
    STAGES,
    attach,
    export_method,
    initialize,
    load,
    locked,
    review,
    status,
    submit,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DOMAIN_CONFIG = REPO_ROOT / "domains" / "black-hole-environment.json"


class FlowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.job = self.root / "job"
        initialize(self.job, "DEMO_ONLY", "emri")

        self.packet = self.root / "handoff.json"
        self.packet.write_text(
            json.dumps(
                {
                    "sources_read": ["synthetic test fixture"],
                    "commands": [],
                    "verified_claims": [],
                    "open_questions": [],
                    "next_action": "review fixture",
                }
            ),
            encoding="utf-8",
        )
        self.record = self.root / "review.json"
        self.review_record()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def review_record(self, decision: str = "PASS", human: bool = False) -> None:
        self.record.write_text(
            json.dumps(
                {
                    "decision": decision,
                    "reviewer": "test fixture reviewer",
                    "reviewer_role": "researcher" if human else "model_auditor",
                    "reason": "Protocol test only, not a scientific judgment",
                    "checks": [{"name": "fixture present", "passed": True}],
                    "human_approval": human,
                }
            ),
            encoding="utf-8",
        )

    def evidence(self, stage: str) -> None:
        for kind in REQUIRED[stage]:
            file_path = self.root / f"{kind}.json"
            if kind == "method_card":
                value = {
                    "method": "Demo energy-budget diagnostic",
                    "validated_domain": "Synthetic test domain only",
                    "assumptions": ["Synthetic assumption"],
                    "units": "G = c = 1",
                    "failure_modes": ["Synthetic failure mode"],
                    "provenance_refs": ["Synthetic fixture ref"],
                }
            else:
                value = {"fixture": "No scientific result claimed"}
            file_path.write_text(json.dumps(value), encoding="utf-8")
            attach(self.job, stage, kind, file_path)

    def advance_to(self, stage: str) -> None:
        for current in STAGES:
            if current == stage:
                return
            if load(self.job)["stages"][current]["status"] == "accepted":
                continue
            self.evidence(current)
            submit(self.job, current, self.packet)
            self.review_record(human=current in ["target", "memory"])
            review(self.job, current, self.record)

    def test_cannot_skip_source_or_reading(self) -> None:
        note = self.root / "note.md"
        note.write_text("test", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Current stage"):
            attach(self.job, "reading", "focused_note", note)

    def test_missing_evidence_prevents_submit(self) -> None:
        with self.assertRaises(ValueError):
            submit(self.job, "triage", self.packet)

    def test_changed_evidence_prevents_acceptance(self) -> None:
        self.evidence("triage")
        submit(self.job, "triage", self.packet)
        artifact = load(self.job)["stages"]["triage"]["artifacts"]["literature_card"]
        (self.job / artifact["path"]).write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "changed/missing"):
            review(self.job, "triage", self.record)

    def test_repair_keeps_current_stage(self) -> None:
        self.evidence("triage")
        submit(self.job, "triage", self.packet)
        self.review_record("REPAIR")
        review(self.job, "triage", self.record)
        self.assertEqual(status(self.job)["current_stage"], "triage")

        self.evidence("triage")
        submit(self.job, "triage", self.packet)
        self.review_record()
        review(self.job, "triage", self.record)
        self.assertEqual(status(self.job)["current_stage"], "source")

    def test_visual_evidence_pending_blocks_source(self) -> None:
        self.advance_to("source")
        self.evidence("source")
        packet_data = json.loads(self.packet.read_text(encoding="utf-8"))
        packet_data.update(requires_visual=True, visual_status="pending")
        self.packet.write_text(json.dumps(packet_data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "visual evidence"):
            submit(self.job, "source", self.packet)

    def test_target_and_memory_need_human_decision(self) -> None:
        for stage in ["target", "memory"]:
            self.advance_to(stage)
            self.evidence(stage)
            submit(self.job, stage, self.packet)
            self.review_record(human=False)
            with self.assertRaisesRegex(ValueError, "researcher decision"):
                review(self.job, stage, self.record)
            self.review_record(human=True)
            review(self.job, stage, self.record)
        self.assertIsNone(status(self.job)["current_stage"])

    def test_incomplete_method_card_rejected(self) -> None:
        self.advance_to("memory")
        bad_card = self.root / "badcard.json"
        bad_card.write_text('{"method": "demo"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Method card"):
            attach(self.job, "memory", "method_card", bad_card)

    def test_jobs_isolated_and_writers_serialized(self) -> None:
        other = self.root / "other"
        initialize(other, "OTHER_DEMO", "spike")
        self.evidence("triage")
        self.assertEqual(load(other)["stages"]["triage"]["status"], "pending")
        with locked(self.job):
            with self.assertRaisesRegex(ValueError, "writer lock"):
                with locked(self.job):
                    pass

    def test_domain_config_validation_and_generic_theme(self) -> None:
        generic_job = self.root / "generic"
        state = initialize(
            generic_job, "Axion_Wall_Paper", "axion-walls", domain="field-theory"
        )
        self.assertEqual(state["domain"], "field-theory")
        self.assertEqual(state["theme"], "axion-walls")

        bad_slug = self.root / "bad-slug"
        with self.assertRaisesRegex(ValueError, "lowercase slug"):
            initialize(bad_slug, "Bad_Paper", "Bad Theme!")

        configured_job = self.root / "configured"
        configured = initialize(
            configured_job,
            "Kavanagh_2020",
            "emri",
            domain_config=DOMAIN_CONFIG,
        )
        self.assertEqual(configured["domain"], "black-hole-environment")
        self.assertEqual(
            configured["target_skill_path"], "Skills/emri-environment/SKILL.md"
        )

        unknown_theme = self.root / "unknown-theme"
        with self.assertRaisesRegex(ValueError, "Unknown theme"):
            initialize(
                unknown_theme,
                "Other_Paper",
                "cosmology",
                domain_config=DOMAIN_CONFIG,
            )

    def test_export_method_requires_accepted_memory_and_integrity(self) -> None:
        with self.assertRaisesRegex(ValueError, "Memory stage must be accepted"):
            export_method(self.job)

        self.advance_to("memory")
        self.evidence("memory")
        submit(self.job, "memory", self.packet)
        self.review_record(human=True)
        review(self.job, "memory", self.record)

        artifact = load(self.job)["stages"]["memory"]["artifacts"]["method_card"]
        (self.job / artifact["path"]).write_text('{"tampered": true}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Changed/missing evidence"):
            export_method(self.job)

    def test_export_method_renders_structured_skill_markdown(self) -> None:
        configured = self.root / "configured-export"
        initialize(
            configured,
            "Kavanagh_2020",
            "emri",
            domain_config=DOMAIN_CONFIG,
        )
        self.job = configured
        self.advance_to("memory")
        self.evidence("memory")
        submit(self.job, "memory", self.packet)
        self.review_record(human=True)
        review(self.job, "memory", self.record)

        out_md = self.root / "exported_method.md"
        markdown = export_method(self.job, out_md)
        self.assertTrue(out_md.is_file())
        self.assertEqual(out_md.read_text(encoding="utf-8"), markdown)

        artifact = load(self.job)["stages"]["memory"]["artifacts"]["method_card"]
        self.assertIn("## Method Card: Demo energy-budget diagnostic", markdown)
        self.assertIn("black-hole-environment / emri", markdown)
        self.assertIn("Skills/emri-environment/SKILL.md", markdown)
        self.assertIn(artifact["sha256"], markdown)
        self.assertIn("test fixture reviewer (researcher)", markdown)
        self.assertIn("### Failure Modes", markdown)


if __name__ == "__main__":
    unittest.main()
