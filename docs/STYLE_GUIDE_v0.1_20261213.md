# LoomSci Formal — style guide v0.1

Date: 2026-12-13
Status: frozen for the E1 Part I pilot.

## 1. Voice

Write as a careful teacher, not as a press release.

- Start from a question, not from a claim.
- State assumptions before symbols.
- Prefer short paragraphs and explicit transitions.
- Explain why a model is small enough to be checkable.
- Say what a result does **not** establish.
- Never upgrade `passed`, `quantitative`, `proved`, or `reviewed` into
  `confirmed` by prose.

## 2. Canonical language and IDs

- English is the canonical prose language.
- Chinese is a C1 overlay that resolves to the same chapter, theorem, claim,
  run, and source IDs.
- Do not create new IDs in a translation.
- Keep machine-readable IDs, field names, and JSON in English.
- Use the exact IDs from `data/en/` and `library/`.

## 3. Chapter shape

Every reading chapter follows the template in
`docs/CHAPTER_TEMPLATE_v0.1_20261213.md`.

Minimum sections:

1. What this chapter asks.
2. Learning objectives.
3. Prerequisites.
4. Physical or mathematical picture.
5. Definitions.
6. Theorems or propositions.
7. Exercises.
8. What this does not claim.

A chapter should not end with a theorem and no evidence boundary.

## 4. Mathematics

- Use `$...$` for inline math and `$$...$$` for display math.
- Define every symbol at first use.
- Keep `hbar = 1` and other unit choices explicit.
- Distinguish a definition from a theorem.
- In numerical pages, always give units.
- For domain walls, distinguish `Delta = sqrt(A/K)` from the conventional width
  `delta = pi Delta`.

## 5. Status language

Keep the axes separate:

```text
formal_status
statement_audit
source_review_status
numerical_status
reproduction_status
composition_status
evidence_status
```

Rules:

- `proved` means the Lean kernel accepted the formal statement.
- `statement_audit: passed` means the formal statement was audited against the
  English statement.
- `numerical_status: passed` means the run manifest and validations passed.
- `reproduction_status: quantitative` means a defined target was matched within
  a stated tolerance.
- `source_review_status: pending` means no stored review event for the target
  sources. Agent and human reviews both count when recorded, and the reviewer
  type is always displayed.
- `evidence_status: open` means physical evidence is not confirmed.

Do not write "confirmed" when the axes say `pending` or `open`.

## 6. Numerical figures

Every figure must answer three questions without requiring the caption:

1. What is the literature value?
2. What is the computed value?
3. What is the uncertainty, tolerance, or residual?

Minimum rules:

- Label literature and computation directly in the figure.
- Use one visual channel consistently, for example red open square for
  literature and blue filled circle for this work.
- If markers are offset for visibility, say so.
- Include a "How to read" sentence above or beside the figure.
- State the units in the figure or axis.
- Do not use a connecting line to imply a fit unless it is a fit.
- A paper-table reproduction must state the table, the units, the tolerance,
  and what was not reproduced.

## 7. Code and run evidence

- Link to the exact code commit, not only `main`.
- Show the exact entrypoint.
- Keep run manifests content-addressed.
- Do not edit a run output after generating its hash.
- A teaching lab may use code without a run manifest, but it must say that it is
  not a numerical claim.

## 8. Exercises

Use three tiers:

- **A. Check**: definitions, signs, degeneracies, limiting cases.
- **B. Derive**: a short analytic calculation.
- **C. Extend**: code, formalization, or source audit.

Each problem set should include at least one "what does this not prove?"
question.

## 9. Chinese overlay

- This section applies only to E1 derivative overlays. C1 Chinese is the primary
  human view and is written first.
- For E1, translate after the English chapter is frozen.
- Keep theorem IDs, definition IDs, and equation labels unchanged.
- Translate captions and "how to read" notes.
- Figure axis labels may remain English in the canonical SVG; if so, the
  Chinese caption must carry the full mapping.

## 10. Release checklist

- `scripts/verify.sh` passes.
- English and Chinese pages have no raw `$` or MathJax errors.
- Figures have direct literature/computed labels.
- Source cards and reproduction records agree.
- Status axes remain separate.
- 390 / 768 / 1200 px page audit passes.
- Release assets and live build-info point to the same version.
