---
name: bh-merger
description: "Use when studying, reproducing, or extending comparable-mass black-hole binary inspiral/merger calculations in any environment — wave dark matter, self-interacting dark matter, scalar fields, ultralight dark matter solitons, and observational constraints on environmental signatures in merger waveforms."
---

# Black Hole Merger With Environment Skill

Theme scope: papers whose subject is a **comparable-mass (or SMBH) binary inspiral/merger** in any environment. This is one of three isolated theme skills; see `Skills/black-hole-environment/SKILL.md` for generic workflow and the other themes.

## Theme Papers (source of truth: `Research_Index.md`)

- `Nishikawa_2019`, `Annulli_2020`, `Bamber_2023`, `Alonso-Alvarez_2024`, `Aurrekoetxea_2024_WaveDM`, `Aurrekoetxea_2024_ScalarDM`, `Chakravarti_2025`, `Machet_Salo_2025`, `Boey_2025`, `Kim_Yang_2025`, `Cheng_2025`, `Guo_2025`, `Roy_2025`.

## Core Modules To Build

- Binary hardening: environmental hardening, final-parsec timescale (`Alonso-Alvarez_2024`), soliton/SIDM response, comparison to GW radiation reaction.
- Wave-DM / scalar-field merger environment: NR benchmark simulations (`Bamber`, `Aurrekoetxea`, `Cheng`, `Machet_Salo`), radial-force domination of dephasing, molecular-state capture.
- Scalar effects on mergers: dephasing in scalar clouds (`Cheng`), ULDM ionization (`Guo`), resonances/duets (`Kim_Yang`), and LVK observational bounds (`Roy`).
- Observables: dephasing, mismatch, LVK/LISA/PTA signatures, stochastic background.

## Current Cohort

The selected sequence is:

```text
Alonso-Alvarez_2024
  -> Guo_2025
  -> Aurrekoetxea_2024_WaveDM
```

This moves from semi-analytic SIDM hardening through boson ionization to a full dynamical wave-DM/NR benchmark. `Alonso-Alvarez_2024` has passed Stage 1 and is active in Stage 2. The focused question is whether its velocity-dependent SIDM construction closes consistently from the isothermal core and spike through binary hardening and survival against orbital-energy deposition. Do not select or implement a reproduction target until the detailed note passes strong-model audit and the target is discussed with the researcher.

For `Aurrekoetxea_2024_WaveDM`, reproduce reduced analytic or post-processing diagnostics before considering any new GRChombo simulation. Use `Workflow/Three_Track_Plan.md` for exact targets, states, ownership, and handoff rules.

## Notes

- This theme advances through its own rough-read, selective detailed-reading/reproduction, and skill-extraction loop; it does not wait for either of the other themes.
- This line contains numerical-relativity-heavy papers. Prefer semi-analytic diagnostics before NR work.
- `Roy_2025` (LVK bounds on scalar-field environments) is the closest to a direct observational inference target; reproduction would start with its angular-momentum exchange formula once the Supplemental Material closed form for `I(v, alpha, q)` is obtained.
