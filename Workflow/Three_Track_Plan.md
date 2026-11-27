# Three-Track Detailed-Reading And Reproduction Plan

Version: 2026-10-03

This is the operational plan for running the three project themes in parallel. `Research_Index.md` remains the full paper inventory; this file fixes the current selected cohort, order, ownership rules, and launch wave.

## Operating Model

- Run one independent OpenCode session and one independent strong-model/Codex thread for each theme.
- The researcher coordinates the three pairs and carries handoff reports between OpenCode and the corresponding strong-model thread.
- Parallelism is across themes. Within one theme, keep only one active paper and move it through the stages sequentially.
- Do not start reproduction before the source extraction and focused detailed note have passed strong-model audit and the researcher and strong model have discussed and fixed a narrow target.
- Do not promote a method into a theme skill before its reproduction or analytic benchmark has passed strong-model audit.

The per-paper state machine is:

```text
rough-ready
  -> extracting
  -> source-checked
  -> reading
  -> read
  -> reproduction-ready
  -> reproducing
  -> checked
  -> skill
```

## Track A: EMRI With Environment

| Order | Paper | State | First narrow target | Theme-skill contribution |
|---|---|---|---|---|
| 1 | `Kavanagh_2020` | `skill` | Fig. 2 energy-budget ratio, already checked | Circular GW+DF balance, feedback diagnostic, evolving distribution function |
| 2 | `Yue_2019` | `source-checked` (active) | Audit Eqs. (17)-(18), then reproduce Fig. 1 $e(p)$ | Orbit-averaged eccentric DF and coupled $(p,e)$ evolution |
| 3 | `Vicente_Cardoso_2022` | `queued` | Weak-field ULDM drag and relativistic correction factor | Wave/scattering derivation of dynamical friction |
| 4 | `Brito_Shah_2023` | `queued` | Resonance locations or spherical-cloud ISCO shift before flux curves | Two-parameter perturbation theory, scalar radiation, floating/sinking resonances |
| 5 | `Mitra_2025` | `queued` | Rotating-spike density profile before FEW mismatch | Kerr action mapping, rotating spikes, waveform interface |

`Li_2022` remains deferred. Its exploratory reproduction is not part of this cohort and must not be used as a validated dependency.

## Track B: Black Hole With Dark Matter Spike

| Order | Paper | State | First narrow target | Theme-skill contribution |
|---|---|---|---|---|
| 1 | `Speeney_2022_pre_EMRI` | `read` (Stage 2 passed) | Discuss and jointly select either a fit-validation target or a full-construction target; do not start implementation before that decision | Newtonian-to-relativistic spike bridge and reusable Schwarzschild profile fits |
| 2 | `Sadeghian_2013` | `queued` | Relativistic capture boundary, then one Schwarzschild density benchmark | Relativistic phase-space integration and inner cutoff |
| 3 | `Ferrer_2017` | `queued` | Schwarzschild limit and one equatorial Kerr density profile | Kerr action variables and spin-dependent spike profiles |
| 4 | `Dosopoulou_2024` | `queued` | Single-power-law distribution function, then fast-particle correction curve | Distribution-aware DF kernel and shallow-cusp failure of Chandrasekhar truncation |
| 5 | `Bertone_2025` | `queued` | Analytic slope checks, then the pre-collapse mound profile | Formation-history dependence and non-adiabatic collapse |

The first paper is deliberately scoped across the paper's original theme boundary. Read the abstract and Sections I-II, including Fig. 1, Eqs. (1)-(8), and Table I, then stop before Section III (`Binary Inspiral within the DM Spike`). This gives a modern, technically explicit bridge from Newtonian adiabatic growth to relativistic Schwarzschild profiles without importing the paper's EMRI, dynamical-friction, dephasing, or waveform calculations. `Gondolo_Silk_1999` remains a targeted provenance source, while `Sadeghian_2013` is the next primary derivation to audit.

## Track C: Black Hole Merger With Environment

| Order | Paper | State | First narrow target | Theme-skill contribution |
|---|---|---|---|---|
| 1 | `Alonso-Alvarez_2024` | `source-checked` (Stage 2 launches next) | Reproduction target deliberately unset; focused reading tests the closure from SIDM core/spike construction through hardening and energy survival | Isothermal SIDM core matching, velocity-dependent spike, final-parsec hardening, and environmental energy reservoir |
| 2 | `Guo_2025` | `queued` | One bound-to-continuum ionization-rate benchmark | Gravitational molecules, ionization, and orbital backreaction |
| 3 | `Aurrekoetxea_2024_WaveDM` | `queued` | Unit conversion and conservation-law/dephasing diagnostic; no full NR rerun initially | Dynamical wave-DM response and radial-force dephasing |

`Sarkar_2025` is not part of the selected cohort. `Alonso-Alvarez_2024` follows the ordinary Stage 1 -> Stage 2 -> jointly selected reproduction route; its Supplemental Material is a required Stage 1 source, not permission to skip detailed reading. The NR-heavy endpoint begins with a reduced analytic or post-processing diagnostic, not a new GRChombo simulation campaign.

## File Ownership During Parallel Work

Each track may edit only its current paper-scoped files:

```text
Literature_Notes/Detailed_Readings/<Theme>/<Paper>_*
Literature_Notes/Detailed_Readings/<Theme>/prompt/<Paper>_*
Reproductions/<Paper>/
Literature_Notes/Logs/Detailed_Reading/<Paper>_*
```

Shared files are single-writer resources:

- `Research_Index.md`
- root and folder `README.md` files
- `Workflow/`
- `Skills/black-hole-environment/SKILL.md`

Update shared files only in an explicit coordination pass. After a paper is checked, its strong-model thread may update only that paper's theme skill (`Skills/emri-environment/SKILL.md`, `Skills/dm-spike/SKILL.md`, or `Skills/bh-merger/SKILL.md`).

Never let OpenCode and the strong-model thread edit the same artifact at the same time. OpenCode finishes and reports; the strong model then audits or patches.

## Required Handoff Packet

Every OpenCode-to-strong-model handoff must report:

1. Track, paper, and completed stage.
2. Files created or modified.
3. Primary sources actually read, including figures.
4. Commands run and dependencies installed.
5. Claims verified directly from sources.
6. Source risks, unresolved physics questions, and blockers.
7. Exact next action requested from the strong model.
8. `git status --short`, with unrelated pre-existing changes identified.

The strong-model response must end with one of:

```text
PASS -> advance to <stage>
REPAIR -> perform the listed bounded fixes
BLOCKED -> wait for the listed researcher decision or missing source
```

## Current Launch Wave

Run these three tasks concurrently in separate OpenCode sessions:

| Track | Task | Prompt |
|---|---|---|
| EMRI | Draft the focused `Yue_2019` Stage 2 detailed note | `Literature_Notes/Detailed_Readings/EMRI_with_Environment/prompt/Yue_2019_detailed_note_prompt.md` |
| Spike | Discuss the `Speeney_2022` reproduction target after Stage 2 PASS; keep fit validation and full construction as distinct options | `Literature_Notes/Detailed_Readings/Black_Hole_with_Dark_Matter_Spike/Speeney_2022_relativistic_spike_detailed_note.md` |
| Merger | Draft the focused `Alonso-Alvarez_2024` Stage 2 detailed note | `Literature_Notes/Detailed_Readings/Black_Hole_Merger_with_Environment/prompt/Alonso-Alvarez_2024_detailed_note_prompt.md` |

Do not advance another paper automatically. Each track advances only after its own strong-model audit, without waiting for the other two tracks.

## Queue Changes

Treat this cohort as versioned rather than permanent. Change order only when a completed audit shows a concrete dependency, inaccessible source, prohibitive computational requirement, or a method gap better filled by another paper. Record the reason in this file and `Research_Index.md`; do not silently substitute papers inside an OpenCode session.
