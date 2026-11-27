# LLM Workflow For Black Hole Environment

The project runs three independent topic tracks:

1. EMRI with environment.
2. Black holes with dark-matter spikes.
3. Black-hole mergers with environment.

Each track has one OpenCode execution session and one strong-model/Codex audit thread. The researcher coordinates their handoffs. The selected cohorts, file ownership, state machine, and launch tasks are defined in `Workflow/Three_Track_Plan.md`.

The operational workflow skills are:

- `Literature_Notes/Skills/batch_rough_notes_skill.md`
- `Literature_Notes/Skills/detailed_reading_skill.md`
- `Reproductions/Skills/reproduction_workflow_skill.md`

## Division Of Labor

### OpenCode Execution Model

Use an inexpensive text model such as DeepSeek for:

- LaTeX section and equation inventory;
- parameter and benchmark extraction;
- first-pass structured notes;
- narrow first-pass reproduction scripts;
- mechanical checks and attempt reports.

Use a model with confirmed native visual input, currently Qwen 3.7 Plus, when Stage 1 requires reading scientific figures. It may combine the text extraction and figure audit in one pass.

The execution model must not have final authority over:

- whether an equation is physically correct;
- consistency between papers;
- the final reproduction target;
- a derived correction absent from the source;
- numerical disagreements;
- promotion into a project skill.

### Strong Model / Codex

Reserve for:

- auditing source extraction against primary material;
- setting the problem-driven Stage 2 reading goal;
- checking derivations, signs, units, and conventions;
- choosing the smallest meaningful reproduction target;
- auditing numerical implementations and discrepancies;
- writing the skill-extraction summary;
- promoting checked methods into the relevant theme skill.

### Researcher

The researcher:

- starts and labels the three OpenCode/strong-model pairs;
- transfers the required handoff packet between each pair;
- makes scientific-priority decisions when alternatives remain;
- approves external downloads, source repair, or computationally expensive expansion;
- triggers the explicit coordination pass for shared files.

## Visual Routing

Figure handling follows `Literature_Notes/Skills/detailed_reading_skill.md`:

1. Render vector figures once with cropping at about 200-250 dpi.
2. Read equations and exact parameter values from LaTeX/source text.
3. Use native visual input for panel structure, axes, curve identities, and qualitative behavior.
4. If native visual input is unavailable, mark `VISUAL_AUDIT_PENDING` and hand off instead of reverse-engineering vector paths.
5. Use OCR or curve digitization only for a bounded value that the selected reproduction genuinely needs.

The executing model must report `NATIVE_VISUAL_INPUT_CONFIRMED` or `NO_NATIVE_VISUAL_INPUT`. A figure essential to the first target cannot remain pending when Stage 1 passes audit.

## Cost Allocation

Token-heavy but mostly mechanical work belongs to the execution model:

- full source extraction;
- equation and parameter inventories;
- caption collection;
- first-pass figure descriptions with native vision;
- boilerplate attempt reports;
- broad rough-note repair.

Expensive reasoning should be spent narrowly on:

- one derivation spine at a time;
- source-risk resolution;
- cross-paper convention normalization;
- numerical debugging after a concrete mismatch exists;
- the final skill update.

## Per-Paper Flow

Within each topic, stages remain serial:

```text
rough note
  -> Stage 1 source extraction
  -> strong audit
  -> Stage 2 focused detailed note
  -> strong audit
  -> reproduction R0/R1/R2
  -> checked result
  -> skill extraction and promotion
```

Do not batch Stage 2 or reproductions across unrelated papers. The three topic tracks provide the parallelism.

## Handoffs And Shared Files

Every OpenCode result must use the handoff packet in `Workflow/Three_Track_Plan.md`. A strong-model audit returns exactly one disposition: `PASS`, `REPAIR`, or `BLOCKED`.

Paper-scoped files have one writer at a time. `Research_Index.md`, root/folder READMEs, `Workflow/`, and the master skill are shared single-writer files. Update them only during an explicit coordination pass so the three sessions do not overwrite each other.

The current launch wave is listed in `Workflow/Three_Track_Plan.md`; there is no global linear paper queue.
