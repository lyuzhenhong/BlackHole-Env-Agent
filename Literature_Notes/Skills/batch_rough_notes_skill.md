# Skill Draft: Batch Rough Reading And Rough Notes

Use this workflow when a low-cost model such as DS needs to process many papers quickly and produce structured rough notes for triage.

This workflow is for coverage and indexing. It is not expert reading, derivation checking, or reproduction planning.

## Purpose

Convert a batch of papers into searchable rough notes that identify:

- physical problem and motivation;
- environment and source class;
- approximation level;
- main claims;
- calculation roadmap;
- key equations and parameters;
- figures/tables;
- candidate reproduction targets;
- unclear or risky points;
- triage category.

## Model Role

The low-cost model should extract and organize information. It should not act as final authority on physics.

Good tasks:

- read LaTeX/PDF text;
- summarize the paper's stated goals and conclusions;
- extract equation numbers, figure captions, parameters, and benchmarks;
- identify missing information and possible convention issues;
- propose rough triage categories.

Reserved for stronger-model or expert review:

- checking whether equations are correct;
- resolving contradictions between papers;
- selecting final reproduction targets;
- debugging numerical mismatches;
- updating stable project-level physics rules.

## Source Handling

Default rule: do not modify `Papers/`.

Exception: if the user explicitly requests a concrete intervention in `Papers/`, the model may perform only that specified action. In that case it must record:

- reason for intervention;
- exact paths added, moved, replaced, or left in place;
- which files should be used or ignored afterward;
- that the operation was user-directed.

For reading:

1. Prefer LaTeX source when it exists.
2. Use PDF extraction only when LaTeX source is missing or incomplete.
3. If a source is mismatched, incomplete, or unavailable, state that clearly in the note.
4. Do not invent paths. Verify paths when possible.

## Math Formatting

All mathematical expressions in rough notes must be Markdown-renderable.

- Inline symbols and short formulas must use `$...$`, e.g. `$q=m_2/m_1$`, `$r_{\rm sp}$`.
- Display equations must use `$$...$$`.
- Do not leave raw LaTeX fragments as plain text when they are mathematical expressions.
- Preserve equation labels or numbers outside the formula when useful, e.g. `Eq. (8):`.
- If copying a long equation from LaTeX, keep the original math content but wrap it in `$$...$$` and remove line-break artifacts that break rendering.
- If a formula is uncertain because it came from PDF extraction, mark it as `formula extraction uncertain`.

Example:

```markdown
Eq. (8), dynamical-friction energy loss:

$$
\frac{dE_{\rm DF}}{dt}
=4\pi (Gm_2)^2 \rho_{\rm DM}(r_2)\,\xi(v)\,v^{-1}\log\Lambda .
$$
```

## Output Location

Write rough notes under the subject folders:

```text
Literature_Notes/Black_Hole_with_Dark_Matter_Spike/
Literature_Notes/EMRI_with_Environment/
Literature_Notes/Black_Hole_Merger_with_Environment/
```

Use filenames:

```text
<AuthorYear_short_title>_rough.md
```

Examples:

```text
Kavanagh_2020_detecting_dm_emri_rough.md
Dosopoulou_2024_dynamical_friction_dm_spikes_rough.md
```

## Rough Note Format

Each rough note should contain:

```markdown
# Rough Note: <Title>

## Bibliographic Info

- Title:
- Authors:
- Year:
- Theme:
- Local PDF:
- Local LaTeX source:
- Note status: rough
- Provenance check:

## One-Paragraph Summary

## Classification

- Source system:
- Environment:
- Spacetime approximation:
- Orbit/dynamics:
- Environment treatment:
- Main observable:

## Motivation And Context

## Physical Setup

## Main Conclusions

## Calculation Roadmap

## Key Equations

## Parameters And Benchmarks

## Figures And Tables

## Candidate Reproduction Targets

## Unclear Or Risky Points

## Cross-Links

## Triage Recommendation

## Suggested Next Action
```

## Triage Categories

- `core`: needed soon for the active theme's next method module.
- `extension`: useful after the baseline is built.
- `context`: background, review, debate, or observational context.
- `heavy`: requires numerical relativity, external data, specialized simulation, or large code infrastructure.
- `unclear`: needs stronger-model or expert review before classification.

Use `core` sparingly. A paper is core only if it is needed for the next module or near-term reproduction inside its own theme.

## Completion Report

For a batch run, write a summary under:

```text
Literature_Notes/Logs/Batch_Rough_Reading/
```

The report should include:

- number of active rough notes;
- notes generated or overwritten;
- source/PDF problems;
- papers requiring manual intervention;
- deprecated duplicates;
- recommended strong-model review queue for each theme;
- recommended first reproduction candidates for each theme, without imposing a cross-theme order.

## Quality Bar

A rough note is acceptable when it includes:

- at least one useful summary paragraph;
- classification;
- main conclusions;
- calculation roadmap;
- key equations or a statement that none were found;
- figures/tables or a statement that they could not be extracted;
- reproduction candidates;
- uncertainty flags;
- triage recommendation.

When time or token budget is limited, prioritize complete but rough coverage over detailed treatment of only a few papers.
