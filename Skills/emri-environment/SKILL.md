---
name: emri-environment
description: "Use when studying, reproducing, or extending EMRI/IMRI inspiral calculations in any environment (dark matter spikes, ultralight dark matter, scalar clouds, solitons, self-interacting dark matter, generic matter), including dynamical friction, dephasing, waveform signatures, and detectability."
---

# EMRI With Environment Skill

Theme scope: papers whose subject is an **EMRI/IMRI inspiral** (any environment). This is one of three isolated theme skills; see `Skills/black-hole-environment/SKILL.md` for generic workflow and the other themes.

## Theme Papers (source of truth: `Research_Index.md`)

- `Kavanagh_2020`, `Li_2022`, `Yue_2019`, `Speeney_2022`, `Banik_2025`, `Vicente_Cardoso_2022`, `Brito_Shah_2023`, `Cole_2023`, `Duque_2024`, `Boey_2024`, `Dyson_2025`, `Li_2025`, `Mitra_2025`, `Polcar_Witzany_2025`, `Xu_2026`.

## Theme Defaults

- Densities/losses are written for a companion of mass `m2` on an orbit around a central mass `m1` (mass ratio `q = m2/m1`).
- Environment enters through an energy/angular-momentum loss term added to the GW radiation-reaction balance; always verify the vacuum limit (`rho -> 0` / coupling -> 0) recovers the Peters/Peters-Mathews result.
- Coulomb logarithm: after Kavanagh N-body calibration, the default for compact-object motion near a central BH is `ln Lambda = ln sqrt(m1/m2)` unless deliberately comparing an older convention (`ln(1/q)`).
- Integration convention: `x = log r` quadrature for many-decade radial ranges to resolve near-ISCO contributions.

## Core Modules To Build

- Inspiral evolution: energy balance, angular-momentum balance, eccentricity evolution (Peters-Mathews + DF), dephasing.
- Drag and friction: Chandrasekhar drag, spike drag, ULDM wave drag, SIDM drag, velocity-dependent corrections, depletion feedback.
- Scalar clouds / ULDM: bound-state spectrum, resonances, floating/sinking orbits, scalar radiation, ionization (relevant to Brito_Shah, Xu, Li_2025, Duque).
- Rotating Kerr environments: rotating spikes (Mitra), Kerr perturbation treatments (Dyson), relativistic matter-surrounded inspirals (Polcar_Witzany).
- Observables: phase shift, SNR, mismatch, distinguishability (Cole), rotating/spike parameter constraints.

## Method Seed: Kavanagh 2020 (baseline, Fig. 2 reproduced and audited)

Use as the baseline method seed for collisionless DM-spike IMRI/EMRI calculations.

- Start from Newtonian circular energy balance with quadrupole GW losses and Chandrasekhar dynamical-friction losses.
- For any fixed-spike calculation, first test self-consistency with the energy-budget ratio

$$
\frac{\Delta E_{\rm DF}(r_2,r_{\rm ISCO})}{\Delta U_{\rm DM}(r_{\rm sp})}.
$$

- If this ratio is order unity or larger, treat the static-spike result as a warning diagnostic rather than a controlled physical prediction.
- Use the N-body calibrated Coulomb logarithm `log Lambda = log sqrt(m1/m2)` unless deliberately comparing an older convention.
- Treat dynamic halo feedback as evolution of `f(E,t)`, reconstruction of `rho_DM(r,t)`, and re-evaluation of the DF term with the depleted local density.
- Fig. 2 plateau values for `(m1,m2)=(1e3,1),(1e4,1),(1e5,1) Msun` are approximately `17.04`, `0.93`, `0.049`.
- Direct log-radius quadrature for `Delta E_DF` agrees with the hypergeometric expression at relative error `~1e-15`.
- Do not confuse Fig. 2 (`m2 = 1 Msun`) with Table I (`m2 = 1.4 Msun`) parameters.
- Dephasing benchmarks (static vs dynamic, q=1e-3, γ=7/3): static `Delta N = 2.1e5`; dynamic `Delta N = 3.1e3`.

## Current Theme Loop

- `Kavanagh_2020` is the checked and skill-integrated seed calculation.
- `Yue_2019` has passed Stage 1 source audit and is the active Stage 2 paper.
- Its detailed reading focuses on orbit-averaged Chandrasekhar drag for eccentric Newtonian IMRIs, the coupled evolution of $(p,e)$, the sign convention in Eqs. (9)-(18), and competition with Peters-Mathews radiation reaction.
- Use Fig. 1, the $e(p)$ evolution for several spike slopes and initial semi-latus recta, as the first reproduction target after Stage 2. The figure confirms $e_0\in\{0.3,0.6,0.9\}$ in every panel; the source does not state an integration termination rule.
- Treat the existing `Li_2022` directory as a deferred exploratory attempt, not as an accepted reproduction or current milestone.

The current cohort is:

```text
Kavanagh_2020
  -> Yue_2019
  -> Vicente_Cardoso_2022
  -> Brito_Shah_2023
  -> Mitra_2025
```

This adds eccentric collisionless drag, wave/ULDM drag, scalar-cloud resonances, and rotating Kerr spikes to the baseline. Use `Workflow/Three_Track_Plan.md` for exact targets, states, ownership, and handoff rules. Do not transition to `Dosopoulou_2024` or `Fischer_Sagunski_2024`; those papers belong to the independent spike track.
