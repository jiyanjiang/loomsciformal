# LoomSci Formal — source review checklist v0.1

Date: 2026-12-13

## Purpose

A source review is not a citation check. It asks whether the source supports
the exact statement, value, or reproduction target that LoomSci attributes to
it.

## 1. Metadata

- [ ] Title matches the source.
- [ ] Author list is complete and correctly ordered.
- [ ] Year, DOI, arXiv ID, and publisher record agree.
- [ ] The source type is correct: paper, book, review, dataset, software, other.
- [ ] The URL resolves to the canonical record.
- [ ] The license or redistribution boundary is recorded.

## 2. Access and reproducibility

- [ ] The target table, figure, or equation is identifiable.
- [ ] The relevant page, table number, or equation number is recorded.
- [ ] Units and conventions are recorded.
- [ ] The source is accessible to the reviewer (agent or human).
- [ ] No full text is redistributed without a compatible license.

## 3. Target values

- [ ] Every target value is transcribed exactly.
- [ ] Decimal places and rounding are preserved.
- [ ] The comparison metric is stated.
- [ ] The tolerance is stated before looking at the result.
- [ ] The numerical method is independent enough for the claim.
- [ ] Failures or mismatches are recorded, not hidden.

## 4. Scope

- [ ] What is reproduced is stated narrowly.
- [ ] What is not reproduced is stated explicitly.
- [ ] A table reproduction is not described as a full simulation.
- [ ] A one-dimensional model is not described as a 2D/3D material study.
- [ ] A finite-size result is not described as a thermodynamic-limit result.

## 5. Status semantics

- [ ] `source_review_status` changes only from stored review events, which may be agent or human.
- [ ] A technical audit may be recorded separately as `technical_audit`.
- [ ] `reproduction_status: quantitative` does not imply `source_confirmed`.
- [ ] `evidence_status` is not promoted by a source audit alone.

## 6. Source card fields

Recommended additional fields for a reviewed source:

```json
{
  "technical_audit": {
    "status": "passed",
    "date": "2026-12-13",
    "target": "Table I",
    "reviewer": "technical audit, not human sign-off",
    "notes": "..."
  }
}
```

A source may have multiple review events. `review_status` is derived from the latest stored event; the reviewer type and id remain explicit.

## 7. Sign-off

A reviewer event must record:

- reviewer type (`agent` or `human`);
- reviewer id or name;
- agent runtime, if applicable;
- date;
- source version or DOI;
- target page/table/figure;
- any unresolved discrepancy;
- the final `review_status`;
- report path and report hash.

An agent review is rendered as `Reviewed by Agent Alice`, never as an
unqualified human review. The build must never set `review_status` without a
stored event and report hash.
