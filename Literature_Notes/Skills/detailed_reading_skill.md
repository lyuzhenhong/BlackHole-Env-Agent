# Skill Draft: Detailed Reading, Source Extraction, And Detailed Notes

Use this workflow when a paper has been selected for serious study before reproduction.

This workflow is more interactive than batch rough reading. A low-cost model may help with source extraction, but a stronger model and the researcher should audit the physics, conventions, and reproduction target.

## Purpose

Turn one selected paper from rough orientation into a reproduction-ready reading record.

The workflow has three outputs:

1. A source extraction package: faithful extraction of sections, equations, figures, parameters, and benchmarks from local sources.
2. A detailed reading note: problem-driven deep study of the paper's core physical model, calculation method, and conclusions.
3. A skill extraction summary: reusable calculation methods and conventions to feed into the paper's subject-theme skill.

## Roles

Low-cost model may:

- extract section maps;
- copy equation labels and LaTeX source;
- collect parameters and figure captions;
- list benchmark numbers;
- identify open questions.

Strong model/researcher should:

- define the specific reading goal for this paper;
- decide which equations matter for that goal;
- check derivations and conventions;
- resolve unit issues;
- compare against related papers;
- choose and refine the first reproduction target;
- judge whether the paper is reproduction-ready.

The skill extraction summary is reserved for the stronger model. It should not be delegated to the low-cost model.

## Source Handling

Default rule: do not modify `Papers/`.

Exception: user-directed source repair is allowed only when the user specifies the concrete operation. Record the provenance in the relevant extraction and log file.

Always list:

- local PDF path;
- local LaTeX source path;
- auxiliary files inspected;
- whether source paths were verified;
- whether any source was ignored because it was mismatched.

## Visual Capability Gate

Stage 1 must not imply that figures were visually checked unless the executing model actually received and inspected rendered figure pixels.

Before making figure-content claims, the executing model must declare one of:

```text
NATIVE_VISUAL_INPUT_CONFIRMED
NO_NATIVE_VISUAL_INPUT
```

Use this order of evidence:

1. LaTeX/source text for exact equations, captions, labels, and stated parameter values.
2. Native visual inspection for panel layout, axes, curve mapping, visible initial points, and qualitative behavior.
3. OCR only for small labels that remain unreadable after a clean render.
4. Curve digitization only after a reproduction target requires numerical values unavailable in the text.

For EPS or vector PDF figures, render all important figures once with cropping enabled at about 200-250 dpi. If native visual input is unavailable, extract the caption and mark the figure `VISUAL_AUDIT_PENDING`. Do not spend a source-extraction pass reverse-engineering PostScript/PDF paths or repeatedly tuning OCR.

For every figure, record its evidence class: `source/caption`, `native visual`, `OCR fallback`, or `digitized`. A source extraction cannot pass strong-model audit while a figure essential to the proposed first reproduction remains `VISUAL_AUDIT_PENDING`.

## Output Location

Detailed-reading artifacts should go under:

```text
Literature_Notes/Detailed_Readings/<Subject>/
```

Use filenames:

```text
<AuthorYear_short_title>_source_extraction.md
<AuthorYear_short_title>_detailed_note.md
<AuthorYear_short_title>_skill_extraction.md
```

Prompts used to coordinate low-cost models should go under:

```text
Literature_Notes/Detailed_Readings/<Subject>/prompt/
```

For cross-subject Stage 1 batches, use:

```text
Literature_Notes/Detailed_Readings/prompt/
```

Use filenames:

```text
prompt/<AuthorYear_short_title>_source_extraction_prompt.md
prompt/<AuthorYear_short_title>_detailed_note_prompt.md
```

Examples:

```text
Literature_Notes/Detailed_Readings/EMRI_with_Environment/Kavanagh_2020_detecting_dm_emri_source_extraction.md
Literature_Notes/Detailed_Readings/EMRI_with_Environment/Kavanagh_2020_detecting_dm_emri_detailed_note.md
Literature_Notes/Detailed_Readings/EMRI_with_Environment/Kavanagh_2020_detecting_dm_emri_skill_extraction.md
Literature_Notes/Detailed_Readings/EMRI_with_Environment/prompt/Kavanagh_2020_source_extraction_prompt.md
Literature_Notes/Detailed_Readings/EMRI_with_Environment/prompt/Kavanagh_2020_detailed_note_prompt.md
```

## Math Formatting

All mathematical expressions must be Markdown-renderable in every detailed-reading artifact.

- Inline formulas use `$...$`.
- Display equations use `$$...$$`.
- Exact equations copied from LaTeX should preserve the mathematical content and be wrapped in display math.
- Equation labels should be recorded outside the display math.
- Do not leave raw unwrapped LaTeX such as `\rho(r)=...` in prose.
- If a formula is rewritten into working form in the detailed note, explicitly distinguish it from the exact source equation.

Use this pattern in source extraction:

```markdown
Eq. (13), total dynamical-friction energy dissipated:

Source LaTeX:

$$
\Delta E_{\rm DF}(r_i,r_f)
=-\int_{r_i}^{r_f}
\frac{dE_{\rm DF}}{dt}
\left(\frac{dr_2}{dt}\right)^{-1}dr_2 .
$$

Purpose: energy-budget comparison with the binding energy of the spike.
```

## Stage 1: Source Extraction Package

The extraction package is deliberately conservative. It should not reinterpret the paper or do new derivations.

Required structure:

```markdown
# Source Extraction: <Author Year Short Title>

## Provenance

## Section Map

## Core Physical Claims

## Exact Equation Inventory

## Figure And Table Inventory

## Parameter And Benchmark Table

## Reproduction-Relevant Material

## Source Risks And Internal Inconsistencies

## Open Questions For Strong Model

## Suggested Formal Reading Plan
```

### Equation Inventory Requirements

For each important equation, include:

- equation number or label;
- exact LaTeX source when available;
- variable definitions found nearby;
- section location;
- purpose in the paper;
- whether it is needed for the candidate reproduction.

Do not silently simplify or rewrite formulas in the extraction package.

### Figure/Table Inventory Requirements

For each important figure/table, include:

- figure/table number;
- source filename if available;
- caption summary;
- plotted/tabulated quantities;
- physical claim supported;
- likely reproduction difficulty;
- equations and parameters needed.

Also state whether the figure was inspected natively, read only through its caption, or handled by a documented fallback.

## Stage 2: Detailed Reading Note

The detailed note is where interpretation begins. It should be written only after the extraction package is available and after the stronger model has chosen a specific reading objective.

The detailed note is not a longer rough note. It should not repeat every section, figure, or broad metadata item. It should be a focused research note on the paper's most important content for our project.

The structure should be short and flexible. Use the paper's actual logic and the current research question to decide section headings.

Recommended minimal structure:

```markdown
# Detailed Note: <Author Year Short Title>

## Reading Goal

## Core Physical Model

## Calculation Method

## Main Result And Interpretation

## Checks, Failure Modes, And Open Questions

## Reproduction Implications
```

Headings may be changed to match the paper. For example, a paper centered on halo feedback may use `Energy Budget`, `Distribution-Function Evolution`, and `Dephasing`; a scalar-cloud paper may use `Bound-State Setup`, `Resonance Condition`, and `Flux Balance`.

What matters is depth, not uniformity.

The detailed note should:

- answer a clearly stated question;
- reconstruct the core physical model in words and equations;
- explain the calculation flow at the level needed to reproduce or modify it;
- identify the central assumptions and where they enter;
- interpret the key result physically;
- state what must be checked before reproduction;
- avoid copying the rough-note structure unless it genuinely serves the reading goal.

## Stage 3: Skill Extraction Summary

The skill extraction summary is written by the stronger model after auditing the source extraction package and detailed reading note.

Purpose: extract reusable methods for the selected paper's subject-theme skill.

Output file:

```text
<AuthorYear_short_title>_skill_extraction.md
```

Required structure:

```markdown
# Skill Extraction: <Author Year Short Title>

## Reusable Method

## Inputs And Assumptions

## Core Equations Or Algorithm

## Validity Regime

## Sanity Checks

## Failure Modes

## How This Updates The Project Skill
```

The summary should focus on methods, not bibliographic content. For example, from a paper like Kavanagh 2020 it might extract:

- Newtonian circular-orbit energy balance with GW and dynamical-friction losses;
- an energy-budget test comparing dynamical-friction work to the binding energy of the DM spike;
- a distribution-function feedback prescription for a dynamically evolving spike.

Integrate validated method summaries only into the paper's theme skill (`Skills/emri-environment/SKILL.md`, `Skills/dm-spike/SKILL.md`, or `Skills/bh-merger/SKILL.md`; see the master index `Skills/black-hole-environment/SKILL.md`).

## Reproduction-Ready Criteria

A paper is ready for reproduction only when:

- the physical problem and motivation are clear;
- the calculation pipeline can be stated as steps;
- the minimum equations for the selected target are identified;
- units and conventions are tracked;
- required parameters and benchmark numbers are available;
- at least one sanity check is stated;
- known uncertainties are explicit;
- the selected target is narrow enough for a first implementation.

## Interaction Pattern

For detailed reading, do not ask a low-cost model to "finish the reading" autonomously.

Use this loop:

1. Low-cost model prepares the source extraction package from local sources.
2. Strong model audits source extraction against the paper.
3. Strong model chooses a focused reading goal from the rough note and extraction package.
4. Strong model writes a paper-specific prompt for the low-cost model to draft the detailed note.
5. Low-cost model drafts the detailed note according to that prompt.
6. Strong model audits and revises; repeat steps 4-6 until the note is reproduction-ready.
7. Strong model writes the skill extraction summary.
8. Only then begin reproduction.

When three theme tracks run in parallel, follow `Workflow/Three_Track_Plan.md`. Parallelism is across themes, not between stages of one paper. Paper-scoped artifacts have one writer at a time; shared index/workflow files are updated only in an explicit coordination pass.

## Logging

If a detailed-reading pass discovers source mismatches, deprecated notes, or prompt failures, record them under:

```text
Literature_Notes/Logs/Detailed_Reading/
```

Do not mix detailed-reading logs into rough-reading logs.
