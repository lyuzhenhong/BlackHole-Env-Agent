# Research Index

Status key:

- `triage`: not yet read in detail.
- `queued`: selected in the current 3-5 paper theme cohort, but not active.
- `extracting`: Stage 1 source extraction in progress.
- `source-checked`: Stage 1 passed strong-model audit.
- `reading`: focused Stage 2 detailed reading in progress.
- `read`: Stage 2 detailed note passed; reproduction target and skill extraction remain pending.
- `reproduction-ready`: detailed note passed and a first target is fixed.
- `reproducing`: calculation/code in progress.
- `checked`: reproduced result verified against paper.
- `skill`: validated reusable methods integrated into the paper's subject-theme skill.

## Black Hole With Dark Matter Spike (intrinsic spike properties)

Papers whose subject is the dark-matter spike itself: formation (adiabatic growth / mounds), density profiles, spike DF formula corrections, and observational evidence of spikes.

| Paper | Source | Latex source | Status | Reproduction priority | Notes |
|---|---|---|---|---|---|
| Gondolo and Silk 1999, Dark matter annihilation at the galactic center | `Papers/Black_Hole_with_Dark_Matter_Spike/Basic_Literatures_Adiabatic_Growth/` | none found | triage | reference | Foundational source retained for provenance and targeted look-up; not selected for a full first-pass workflow. The modern entry point is the pre-EMRI spike calculation in `Speeney_2022`. |
| Sadeghian et al. 2013, Dark-matter distributions around massive black holes | `Papers/Black_Hole_with_Dark_Matter_Spike/Basic_Literatures_Adiabatic_Growth/` | none found | queued | high | Cohort 2: GR treatment of spike profiles. |
| Ferrer et al. 2017, Dark matter spikes near Kerr black holes | `Papers/Black_Hole_with_Dark_Matter_Spike/Basic_Literatures_Adiabatic_Growth/` | none found | queued | medium | Cohort 3: Kerr/relativistic extension. |
| Dosopoulou 2024, Dynamical friction in dark matter spikes | `Papers/Black_Hole_with_Dark_Matter_Spike/` | `Papers/Black_Hole_with_Dark_Matter_Spike/latex_sources/Dosopoulou_2024/` | queued | high | Cohort 4: fast-particle correction; existing Stage 1 is not yet accepted. |
| Fischer and Sagunski 2024, Dynamical friction from SIDM | `Papers/Black_Hole_with_Dark_Matter_Spike/` | `Papers/Black_Hole_with_Dark_Matter_Spike/latex_sources/Fischer_Sagunski_2024/` | triage | medium | Spike DF under self-interactions vs collisionless (moved from EMRI theme). |
| Chan and Lee 2024, Evidence for a density spike in OJ 287 | `Papers/Black_Hole_with_Dark_Matter_Spike/` | `Papers/Black_Hole_with_Dark_Matter_Spike/latex_sources/Chan_Lee_2024/` | triage | medium | Observational inference target. |
| Bertone et al. 2025, Dark Matter Mounds | `Papers/Black_Hole_with_Dark_Matter_Spike/` | `Papers/Black_Hole_with_Dark_Matter_Spike/latex_sources/Bertone_2025/` | queued | medium | Cohort 5: realistic formation history and shallow mounds. |
| Deb et al. 2025, Evidence of spike around OJ 287 primary | `Papers/Black_Hole_with_Dark_Matter_Spike/` | `Papers/Black_Hole_with_Dark_Matter_Spike/latex_sources/Deb_2025/` | triage | medium | Related to OJ 287 inference. |

## EMRI With Environment

Papers whose subject is an EMRI/IMRI inspiral, with the environment (DM spike, ULDM, scalar cloud, SIDM, generic matter, etc.) treated as a parameter.

| Paper | Source | Latex source | Status | Reproduction priority | Notes |
|---|---|---|---|---|---|
| Kavanagh et al. 2020, Detecting dark matter around black holes with gravitational waves | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Kavanagh_2020/` | skill | high | Fig. 2 reproduced and audited; method seed integrated. |
| Li et al. 2022, Probing dark matter spikes via EMRIs | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Li_2022/` | triage | high | Deferred exploratory attempt failed audit; repair its source extraction before any future restart. |
| Yue 2019, Dark matter minispike and eccentricity enhancement | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Yue_2019/` | source-checked | high | Active EMRI paper; Stage 1 passed, Stage 2 targets the coupled $(p,e)$ system and Fig. 1. |
| Speeney et al. 2022, Impact of relativistic corrections on the detectability of dark-matter spikes with gravitational waves | `Papers/EMRI_with_Environment/` | none found | read | high | Cross-theme spike gateway selected only for the abstract and Sections I-II: adiabatic growth, relativistic phase-space construction, Fig. 1, Eqs. (1)-(8), and Table I. Stage 2 passed after two bounded repairs. Reproduction target selection and Stage 3 skill extraction remain pending. |
| Banik et al. 2025, SIDM echoes from BBH mergers | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Banik_2025/` | triage | medium | IMRI (q=1e-4/1e-2) in SIDM spikes (KETJU N-body); "BBH" in title but source is IMRI. |
| Vicente and Cardoso 2022, Dynamical friction of black holes in ultralight dark matter | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Vicente_Cardoso_2022/` | queued | high | EMRI cohort 3: wave/ULDM friction module. |
| Brito and Shah 2023, EMRIs into scalar clouds | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Brito_Shah_2023/` | queued | high | EMRI cohort 4: scalar-cloud perturbation and resonance module. |
| Cole et al. 2023, Distinguishing environmental effects on waveforms | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Cole_2023/` | triage | medium | IMRI/EMRI model-comparison perspective (despite "BBH" in original title). |
| Duque 2024, EMRIs in ultralight dark matter | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Duque_2024/` | triage | high | Broad ULDM EMRI reference. |
| Boey et al. 2024, Dynamical friction and black holes in ULDM solitons | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Boey_2024/` | triage | medium | Soliton drag. |
| Dyson et al. 2025, Environmental effects in EMRIs in Kerr | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Dyson_2025/` | triage | high | Kerr perturbations to environment. |
| Li et al. 2025, EMRI within ultralight scalar cloud I | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Li_2025/` | triage | medium | Scalar radiation. |
| Mitra et al. 2025, EMRIs in rotating dark matter spikes | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Mitra_2025/` | queued | high | EMRI cohort 5: rotating Kerr spike and FEW interface. |
| Polcar and Witzany 2025, Relativistic inspirals into black holes surrounded by matter | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Polcar_Witzany_2025/` | triage | high | Relativistic matter-surrounded inspiral. |
| Xu et al. 2026, Resonances as scalar-cloud signatures in eccentric EMRIs | `Papers/EMRI_with_Environment/` | `Papers/EMRI_with_Environment/latex_sources/Xu_2026/` | triage | medium | Latest scalar-cloud resonance paper in collection. |

## Black Hole Merger With Environment

Papers whose subject is a comparable-mass BH binary inspiral/merger, with the environment treated as a parameter.

| Paper | Source | Latex source | Status | Reproduction priority | Notes |
|---|---|---|---|---|---|
| Nishikawa et al. 2019, PBH mergers in dark-matter spikes | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Nishikawa_2019/` | triage | medium | Spike-enhanced PBH merger rate/SNR. |
| Annulli et al. 2020, Response of ULDM to SMBHs and binaries | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Annulli_2020/` | triage | medium | Scalar/ULDM response. |
| Bamber et al. 2023, Black hole merger simulations in wave DM | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Bamber_2023/` | triage | medium | Numerical simulation benchmark. |
| Alonso-Alvarez et al. 2024, SIDM solves final parsec problem | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Alonso-Alvarez_2024/` | source-checked | high | Stage 1 passed strong-model audit. Active Stage 2 asks whether the SIDM core/spike can simultaneously supply sufficient hardening and survive the deposited orbital energy; the reproduction target remains unset. |
| Aurrekoetxea et al. 2024, Equal-mass BH mergers in wave DM | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Aurrekoetxea_2024_WaveDM/` | queued | medium | Merger cohort 4: NR endpoint, beginning with reduced diagnostics. |
| Aurrekoetxea et al. 2024, Self-interacting scalar DM around BBHs | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Aurrekoetxea_2024_ScalarDM/` | triage | medium | Scalar self-interaction simulations. |
| Chakravarti et al. 2025, Effect of ULDM on compact binary mergers | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Chakravarti_2025/` | triage | medium | Compact-binary merger population/effect. |
| Machet and Salo 2025, Scalar fields from nonlinear sigma models | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Machet_Salo_2025/` | triage | low | Specialized scalar-field model. |
| Boey et al. 2025, SMBH binaries in ULDM solitons | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Boey_2025/` | triage | medium | Soliton-assisted binary evolution. |
| Kim and Yang 2025, Resonating BBHs within ULDM | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Kim_Yang_2025/` | triage | medium | Resonance/duet mechanism. |
| Cheng et al. 2025, Dephasing in BBH mergers surrounded by scalar clouds | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Cheng_2025/` | triage | medium | Merger dephasing; likely NR-heavy. |
| Guo et al. 2025, Ultralight boson ionization from comparable-mass BBHs | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Guo_2025/` | queued | medium | Merger cohort 3: gravitational molecules and boson-cloud ionization. |
| Sarkar 2025, ULDM self-coupling via GW background | `Papers/Black_Hole_Merger_with_Environment/` | `Papers/Black_Hole_Merger_with_Environment/latex_sources/Sarkar_2025/` | triage | low | Retained in the full inventory but removed from the selected merger cohort. |
| Roy et al. 2025, Scalar fields around black hole binaries in LVK | `Papers/Black_Hole_Merger_with_Environment/` | none found | triage | extension | First LVK bounds on scalar-field environments from GW phasing; GW190728 tentative evidence. |

## Reviews (context)

Cross-topic reviews remain context and citation-routing resources unless the researcher explicitly selects one after discussion.

| Paper | Source | Latex source | Status | Reproduction priority | Notes |
|---|---|---|---|---|---|
| Bertone 2024, Dark matter, black holes, and gravitational waves | `Papers/Reviews/` | `Papers/Reviews/latex_sources/Bertone_2024/` | triage | context | Broad cross-topic review retained for orientation and bibliography; not selected for the spike detailed-reading cohort. |

## Independent Theme Queues

- **EMRI:** `Kavanagh_2020 -> Yue_2019 -> Vicente_Cardoso_2022 -> Brito_Shah_2023 -> Mitra_2025`.
- **Dark-matter spike:** `Speeney_2022_pre_EMRI -> Sadeghian_2013 -> Ferrer_2017 -> Dosopoulou_2024 -> Bertone_2025`.
- **BH merger:** `Alonso-Alvarez_2024 -> Guo_2025 -> Aurrekoetxea_2024_WaveDM`.

The operational source of truth for ordering, first targets, ownership, and handoffs is `Workflow/Three_Track_Plan.md`.
