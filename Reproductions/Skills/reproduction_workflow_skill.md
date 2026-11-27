# Skill Draft: Paper Reproduction Workflow

Use this workflow after a paper has passed the detailed-reading gate and has a selected first reproduction target.

## Purpose

Turn an audited reading record into a reproducible calculation, with enough logging that failures are useful rather than opaque.

Reproduction should proceed from the narrowest diagnostic target to harder observables. Do not begin with a full waveform, full dynamic simulation, or full table unless a simpler figure or scaling has already been reproduced.

## Roles

Low-cost model may:

- create a first-pass script or notebook in the paper's reproduction directory;
- transcribe equations already identified in detailed reading;
- assemble parameters and unit conversions;
- generate plots, CSV files, and run logs;
- compare its output with qualitative paper expectations;
- write an attempt report with unresolved problems.

Strong model/researcher should:

- choose the reproduction target;
- approve the physical equations and conventions;
- check sign conventions and unit systems;
- diagnose numerical disagreements;
- decide whether a mismatch is physics, implementation, or source interpretation;
- promote validated methods into the paper's theme skill (`Skills/emri-environment/SKILL.md`, `Skills/dm-spike/SKILL.md`, or `Skills/bh-merger/SKILL.md`).

## Parallel-Track Ownership

When the three topic tracks run concurrently, parallelism is across papers in different themes. Within one reproduction directory, OpenCode completes and reports an attempt before the strong model audits or edits it.

- A track may modify only its active `Reproductions/<Paper>/` directory and paper-scoped logs.
- Do not edit `Research_Index.md`, `Workflow/`, root/folder READMEs, or the master skill during an attempt.
- Update a theme skill only after Stage R2 accepts the result, and only from that theme's strong-model thread.
- Follow the handoff packet and single-writer rules in `Workflow/Three_Track_Plan.md`.

## Directory Layout

Each paper should use:

```text
Reproductions/<AuthorYear_short_title>/
├── README.md
├── derivation.md
├── prompt/
├── src/
├── data/
├── figures/
├── attempts/
└── logs/
```

Recommended file roles:

- `README.md`: stable reproduction plan, target, status, success criteria.
- `derivation.md`: working derivation and equation-to-code map.
- `prompt/`: prompts sent to low-cost models.
- `src/`: scripts and notebooks.
- `data/`: generated tables, CSV files, intermediate numerical data.
- `figures/`: generated plots.
- `attempts/`: model-written attempt summaries.
- `logs/`: local run logs, audit notes, and comparison notes.

## Reproduction Stages

### Stage R0: Setup

Create the paper directory and record:

- source paper paths;
- reading-note paths;
- exact first target;
- equations needed;
- parameters and units;
- expected qualitative behavior;
- minimum success criterion.

### Stage R1: First Low-Cost Attempt

Give the low-cost model a narrow prompt. It should produce code plus an attempt report, not a final claim of success.

The attempt report must include:

- files created or modified;
- equations implemented;
- parameters and units used;
- command used to run the code;
- generated outputs;
- comparison against paper expectations;
- failures, uncertainties, and suspected causes.

### Stage R2: Strong Audit

Audit:

- equation transcription;
- unit system and constants;
- sign conventions;
- numerical integration choices;
- plotted axes and scaling;
- agreement with expected qualitative behavior;
- whether benchmark values or curves match within the chosen criterion.

### Stage R3: Repair Or Promote

If the result fails, issue a targeted repair prompt or take over the implementation.

If the result passes, record:

- the validated command;
- the final figure/table;
- the agreement criterion;
- reusable method updates for the paper's subject-theme skill.

## Math And Code Conventions

- Use Markdown math `$...$` and `$$...$$` in notes and reports.
- Prefer a single transparent Python script for the first pass.
- Keep physical constants and unit conversions explicit.
- Use structured functions for each physical quantity, e.g. density, enclosed mass, binding energy, energy-loss term.
- Generate machine-readable output in `data/` in addition to plots.
- Do not overwrite raw paper files in `Papers/`.
- Do not modify detailed-reading notes during reproduction unless the strong model explicitly decides that the reading note contained an error.

## Dependency Policy

For first-pass numerical reproductions, low-cost models may install common scientific Python dependencies if the current environment lacks them. Prefer an existing project virtual environment; otherwise use a local virtual environment inside the reproduction directory.

Allowed dependency installation should be narrow and logged:

- list dependencies in the paper reproduction directory, e.g. `requirements.txt`;
- install only the packages needed for the target;
- record the Python interpreter, install command, and package versions in the attempt report;
- do not download external paper data, external code repositories, or reference implementations unless the strong model/researcher explicitly approves.

## Success Criteria

A first reproduction attempt is useful if it produces:

- a runnable script;
- a generated figure/table or numerical benchmark;
- a written comparison against the paper;
- explicit unresolved issues.

A reproduction is accepted only after strong audit confirms:

- correct target and parameter set;
- correct units and conventions;
- correct signs;
- stable numerical behavior;
- agreement with the paper at the level appropriate to the target.
