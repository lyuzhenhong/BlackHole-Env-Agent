---
name: black-hole-environment
description: "Master index for the black-hole-environment project skill. Use for the generic reading/reproduction workflow, and route theme-specific method content to the three isolated theme skills: emri-environment, dm-spike, bh-merger."
---

# Black Hole Environment Skill (Master Index)

The project is organized into **three independent research themes**, each with its own literature queue and skill file:

| Theme | Skill file | Scope |
|---|---|---|
| EMRI | `Skills/emri-environment/SKILL.md` | EMRI/IMRI inspiral in any environment |
| Dark matter spike | `Skills/dm-spike/SKILL.md` | The spike itself (intrinsic properties) |
| BH merger | `Skills/bh-merger/SKILL.md` | Comparable-mass binary inspiral/merger in any environment |

Classify a paper by its research subject, not by the environment type. Cross-topic reviews live in `Papers/Reviews/` for context and do not enter a reproduction pipeline.

## Theme-Isolated Development Loop

Run the following loop independently inside each theme:

1. Rough-read all available papers in that theme and maintain its paper map.
2. Select only the papers that fill a current methodological or physical gap.
3. For each selected paper, complete source extraction, focused detailed reading, and a reproduction-readiness audit.
4. Reproduce the smallest target that tests the paper's core calculation, then expand only when justified.
5. Extract validated formulas, algorithms, conventions, diagnostics, and failure modes into that theme's `SKILL.md`.
6. Select the next paper from the same theme according to the remaining gaps in that theme skill.

There is no global linear paper queue and no required ordering between the three themes. A paper in another theme may be cited for comparison, but it does not become the next target of the active theme. Update a theme skill only with material validated through that theme's own selected papers.

## Three-Track Parallel Execution

Use `Workflow/Three_Track_Plan.md` for the current 3-5 paper cohorts, state machine, launch wave, handoff packet, and file ownership.

- Run one active paper per theme; the three themes may advance concurrently.
- Within a paper, OpenCode execution and strong-model audit are sequential, never concurrent edits to one artifact.
- Paper-scoped files belong to the active track. Shared workflow/index files are single-writer and change only in an explicit coordination pass.
- A track advances after its own audit and does not wait for the other two tracks.

## Generic Workflow

For a paper selected after rough-reading triage:

1. Start with a source extraction package and focused detailed reading note in `Literature_Notes/`; do not begin reproduction code until the physical problem, motivation, conclusions, and calculation roadmap are clear.
2. Identify the environment: cold dark matter spike, SIDM, ULDM/scalar cloud, baryonic gas, generic matter profile, or effective perturbation.
3. Identify the source: EMRI, IMRI, comparable-mass BBH, SMBH binary, isolated black hole, or observational inference system.
4. Extract the hierarchy of approximations:
   - spacetime: Newtonian, Schwarzschild, Kerr, post-Newtonian, EOB, perturbation theory, or numerical relativity;
   - environment: fixed background, adiabatically evolving, self-gravitating, depleted, resonant, or fully dynamical;
   - orbit: circular, eccentric, equatorial, generic Kerr, or merger/plunge.
5. Normalize conventions before coding:
   - units and factors of `G`, `c`, and black-hole mass;
   - radius definition and coordinate system;
   - density normalization and inner cutoff;
   - Coulomb logarithm or wave-scattering analogue for friction;
   - sign conventions for energy and angular-momentum fluxes.
6. Choose a minimal reproduction target before attempting the full paper (see Reproduction Target Rules).
7. Compare against the paper with a quantitative tolerance or an explicit qualitative criterion.
8. After the reproduction is audited, record reusable formulas, algorithms, validation checks, and failure modes in the paper's theme skill.

## Literature Card Template

For every selected detailed-reading paper, capture:

- citation and local paths;
- physical question;
- model ingredients;
- main equations;
- approximations;
- parameter choices;
- observables;
- reproduced target;
- limitations and possible extensions;
- relation to other papers in this workspace.

## Reproduction Target Rules

Prefer targets in this order:

1. A plotted analytic scaling or limiting behavior.
2. A single ODE evolution curve.
3. A table or benchmark value.
4. A full waveform or numerical-relativity result only after a simpler diagnostic has been reproduced.

For the first pass, prefer transparent semi-analytic code over optimizing performance.

## Generic Validation Checks

- Recover the vacuum result when environmental density or coupling goes to zero.
- Recover Chandrasekhar-like drag in the appropriate collisionless and nonrelativistic limit.
- Check scaling with density normalization, compact-object mass, central black-hole mass, and orbital radius.
- Verify energy and angular-momentum signs.
- Track whether density evolution is included or the environment is fixed.
- Use the same coordinate radius and mass convention as the source paper before comparing plots.

## Provenance

- `2026-08` — split the previous `SKILL.md` into the three theme skills. The Kavanagh 2020 method seed now lives in `Skills/emri-environment/SKILL.md`.
