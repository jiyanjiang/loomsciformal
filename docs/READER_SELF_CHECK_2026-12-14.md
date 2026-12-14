# LoomSci Formal — human-reader minimum self-check

Date: 2026-12-14
Scope: C1 Chinese human edition, minimal readable/presentable state before D0.
Verdict: **passed with two copy fixes applied**.

## 1. Checks

| Check | Result |
|---|---|
| Chinese entry page has a clear start | passed: three part entry cards, then all-chapter directory |
| Linear reading path | passed: Part I → Part II → Part III, with per-part resources |
| Chapter cards show C1 part label | passed: Part I/II/III labels, not upstream part titles |
| Part resource back links | passed: each returns to its own part |
| Navigation card copy | passed: type + title + one-sentence intro; no "why related" block |
| Human-readable status boundary | passed: proved/passed/reviewed/quantitative/open stay separate |
| English human route boundary | passed: no `/formal/book/`, `/formal/preview/`, `/formal/en/`, or English chapter/mechanism directories in public output |
| Site pages | 62 pages |
| Internal links | 930 checked, 0 broken |
| Responsive layout | 390 / 768 / 1200 px: 0 pages with overflow |
| MathJax | 0 MathJax errors; no raw `$` on mobile check |
| Full formal gate | `scripts/verify.sh` passed; 20 Python tests; Lean audit passed |
| Fact database | schema `0006_source_review_report`; 61 routes; 9 editorial pages; 2 source reviews |

## 2. Findings fixed during this self-check

1. **Homepage stale next-stage copy**  
   The Chinese home page still said the next step was "finish source review or
   continue a finite model". Updated to point to the research-library direction:
   recent-preprint reproduction and evidence deposition.

2. **Homepage numerical evidence copy too narrow**  
   It described only SSH exact diagonalization. Updated to point to the
   numerical evidence overview covering SSH ED, Heisenberg DMRG, LLG, and Co
   domain-wall reproduction.

3. **Homepage chapter directory orientation**  
   Renamed the long chapter grid to "全部章节" and added a note that a first-time
   reader should start with Part I.

Earlier fixes verified in this state:

- Part II chapter cards show `第二部分`, not `Many-body foundations`;
- Part II resource pages return to Part II;
- chapter page headers use the C1 part label.

## 3. What this self-check does not claim

- It does not claim the Chinese edition is a complete textbook.
- It does not claim the frontier preprint reproduction loop is built yet.
- It does not claim mechanism source review is complete; mechanism sources
  remain `pending`.
- It does not claim numerical agreement or formal proof is physical
  confirmation.

## 4. Decision

The minimal human-readable state is presentable and suitable as the base for
D0. The next documents are:

- `docs/design/RESEARCH_LIBRARY_TOP_DESIGN_v0.1.md`
- `docs/design/FRONTIER_TAXONOMY_v0.1.md`
- `docs/sop/FRONTIER_REPRODUCTION_SOP_v0.1.md`

No separate English human edition, new model, or new numerical claim was added
by this self-check.
