# Instructions for assistants working on this project

Read `README.md` and `docs/设计说明.md`. This repository contains a human-supervised theoretical-physics research workflow, domain skills (`Skills/`), and an evidence-gated bookkeeping CLI (`research_flow.cli`).

- Read `Skills/README.md` and `Research_Index.md` before using any domain theme skill. Imported literature queues and protocols are research snapshots (`2026-10-09`), not automatic authorization to launch historical tasks.
- Preserve the distinction between validated method seeds (such as `Kavanagh_2020`) and queued or unverified modules. Some referenced papers, detailed notes, and simulation logs remain outside this public snapshot; report missing evidence rather than claiming it was inspected.
- Keep synthetic protocol fixtures (`examples/demo.py`) separate from real paper walkthroughs (`examples/kavanagh2020-method-seed/`) and live research jobs.
- Use `research_flow.cli` to record stage artifacts, handoffs, reviews, and method-card exports. Do not bypass stages, alter thresholds to force `PASS`, fabricate sources, or promote `target` / `memory` without explicit researcher approval (`reviewer_role: "researcher"`, `human_approval: true`).
- Never alter the byte contents of the 10 snapshot files hashed in `Skills/SOURCES.json`.
