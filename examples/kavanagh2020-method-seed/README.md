# Kavanagh et al. (2020) — Worked Protocol Walkthrough

This directory provides a realistic, evidence-gated protocol walkthrough reconstructed from the audited method seed recorded in [`Skills/emri-environment/SKILL.md`](../../Skills/emri-environment/SKILL.md) for **Kavanagh et al. (2020)** (*Detecting dark matter around black holes with gravitational waves*, Phys. Rev. D 102, 083006 / arXiv:2002.12811).

It demonstrates how `research_flow.cli` enforces:

1. Domain-configured initialization (`--domain-config domains/black-hole-environment.json`, `--theme emri`).
2. Sequential stage gating (`triage -> source -> reading -> target -> reproduction -> memory`).
3. A realistic `REPAIR -> PASS` loop during `reproduction` (catching a parameter mismatch between Fig. 2's $m_2 = 1\,M_\odot$ and Table I's $m_2 = 1.4\,M_\odot$).
4. Researcher-only approval gates on `target` and `memory`.
5. Exporting the verified `method_card.json` into Skill-ready Markdown via `export-method`.

> **Provenance note:** All physics conventions and benchmark numbers here match the audited `Kavanagh_2020` record already preserved in `Skills/emri-environment/SKILL.md`. Running `run_example.py` replays the protocol bookkeeping against these pre-existing records; it does not execute a new numerical N-body or ODE simulation.

## Run

```bash
python3 examples/kavanagh2020-method-seed/run_example.py --out runs/kavanagh2020-walkthrough
```
