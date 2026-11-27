---
name: dm-spike
description: "Use when studying, reproducing, or extending calculations on the dark-matter spike itself — adiabatic growth and alternative formation histories (mounds), relativistic/Kerr density profiles, spike dynamical-friction formula corrections (collisionless fast-particle and self-interacting cases), and observational evidence of spikes around black holes."
---

# Dark Matter Spike Skill

Theme scope: papers whose subject is the **spike itself** (intrinsic properties), not its effect on a specific inspiral. This is one of three isolated theme skills; see `Skills/black-hole-environment/SKILL.md` for generic workflow and the other themes.

## Theme Papers (source of truth: `Research_Index.md`)

- `Speeney_2022_pre_EMRI` (modern technical bridge from adiabatic growth to relativistic Schwarzschild profiles), `Gondolo_Silk_1999` (foundational adiabatic-growth reference), `Sadeghian_2013` (GR profiles), `Ferrer_2017` (Kerr profiles), `Dosopoulou_2024` (fast-particle DF correction), `Fischer_Sagunski_2024` (SIDM spike DF correction), `Bertone_2025` (mounds), `Chan_Lee_2024` / `Deb_2025` (OJ 287 evidence/debate).

## Core Modules To Build

- Spike profiles: adiabatic growth slope `gamma_sp = (9 - 2 gamma)/(4 - gamma)` (NFW -> 7/3), relativistic inner cutoff (`4R_s` Newtonian vs `2R_s` GR), annihilation plateau, finite age, mounds (slope ~ -1), rotating-spike extensions.
- Spike DF: Chandrasekhar formula, fast-particle correction (diverges as inner slope -> 0.5), Eddington inversion for broken power-law, self-interaction corrections.
- Convention normalization targets: spike radius, inner cutoff, density normalization, Coulomb logarithm.
- Validation checks: recover Chandrasekhar in the collisionless nonrelativistic limit; check scaling with slope and normalization; track whether density evolution is included.

## Current Cohort

The selected sequence is:

```text
Speeney_2022_pre_EMRI
  -> Sadeghian_2013
  -> Ferrer_2017
  -> Dosopoulou_2024
  -> Bertone_2025
```

This starts from the technically explicit spike calculation in `Speeney_2022`, restricted to the abstract and Sections I-II through Eq. (8), Fig. 1, and Table I. Stop before Section III so that EMRI dynamics, dynamical friction, dephasing, and waveform modeling do not enter this theme pass. The repaired rough note, Stage 1 source extraction, and Stage 2 detailed note have passed audit. The researcher and strong model must now choose between a narrow fit-validation target and a substantially larger full-construction target before any implementation begins. Stage 3 skill extraction remains a separate strong-model task. `Gondolo_Silk_1999` is consulted selectively for provenance, and `Sadeghian_2013` supplies the primary relativistic derivation.

Use `Workflow/Three_Track_Plan.md` for states, targets, ownership, and handoff rules. The existing `Dosopoulou_2024` extraction is not accepted merely because it exists; audit or replace it when that paper becomes active.
