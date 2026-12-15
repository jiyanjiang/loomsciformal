# LoomSci Formal design and self-check v0.1

Date: 2026-12-13  
Status: working standard for N1.2 and later releases.

## 1. Design

### 1.1 One fact layer, two language views

Facts exist once:

```text
model_id
claim_id
theorem_id
mechanism_id
run_id
source_id
reproduction_id
```

Rules:

- IDs and statuses are language-neutral.
- English and Chinese pages resolve to the same IDs.
- Chinese overlays never create new theorem IDs or run IDs.
- The fact layer stores evidence links and status axes, not duplicate prose.
- English is the canonical editorial prose; Chinese is a C1 overlay.
- Agent fact export is planned at `data/facts/`.
- `data/en/` remains an English view for backward compatibility.

### 1.2 Schema / abstraction layer

The schema layer defines what a fact is:

```text
schemas/model.schema.json
schemas/claim.schema.json
schemas/numerical-run.schema.json
schemas/reproduction.schema.json
```

It is not prose and not HTML. It defines entity types, references, statuses,
hashes, and provenance.

### 1.3 Presentation layer

- `content/en/` — English human narrative;
- `content/zh/` — C1 Chinese overlays;
- HTML pages — generated reading views;
- `data/en/` — English agent view;
- `data/facts/` — canonical fact export (N1.2);
- GitHub — source, releases, feedback.

### 1.4 One feedback target per fact

- A `claim_id` is the feedback anchor for numerical claims.
- A chapter/mechanism ID is the feedback anchor for formal pages.
- English and Chinese pages link to the same GitHub Issue/Discussion.
- Language is metadata in the issue body, never a separate tracker.
- Issues = structured corrections/reproduction reports.
- Discussions = open questions and method discussion.

## 2. Self-check gates

### G1 — Repository and release

- `main` is the default branch.
- No uncommitted changes.
- Release tag points to a commit with working CI.
- GitHub Release assets exist and download with HTTP 200.
- Site build-info points to the release assets.

### G2 — Formal layer

- `scripts/verify.sh` passes.
- `scripts/check_lean.py` passes.
- No `sorry` / `admit` / `native_decide`.
- Only allowed axioms:
  - `propext`
  - `Classical.choice`
  - `Quot.sound`
- `formal_status` and `statement_audit` are separate.
- `proved` is never written as `confirmed`.

### G3 — Agent data

- Counts and IDs match between chapter data, theorem data, and mechanism data.
- Every theorem has a Lean declaration mapping.
- Every run output hash validates.
- No CJK in generated agent JSON.
- Fact export contains stable IDs and status axes.
- English and Chinese views resolve to the same fact IDs.

### G4 — Numerical layer

- Every run has a deterministic manifest:
  - code commit;
  - environment;
  - parameters and units;
  - seeds;
  - convergence;
  - output hashes;
  - validation.
- `numerical_status` is derived, not hand-written.
- Numerical pass is not `proved`.
- Reproduction status is separate.
- Figures are generated from run outputs, not hand-drawn replacements.

### G5 — Human pages

- 390 / 768 / 1200 widths: no page-level horizontal overflow.
- MathJax renders; no raw `$`.
- C1 pages have real newlines and single-backslash LaTeX.
- Long Lean declaration lists scroll inside cards.
- Page links work; 0 broken internal links.
- A numerical page has:
  - natural-language description;
  - at least one meaningful figure;
  - code link;
  - feedback link;
  - explicit limitations.

### G6 — Feedback and security

- Issues and Discussions enabled.
- Categories exist:
  - Announcements
  - Corrections
  - General
  - Numerical reproduction
  - Q&A
  - Source requests
- Issue templates and labels exist.
- Default branch protected by an active ruleset:
  - restrict deletions;
  - block force pushes.
- Private vulnerability reporting enabled.
- Dependabot alerts and security updates enabled.
- Malware alerts enabled.
- Secret scanning and push protection enabled.

### G7 — Licensing and provenance

- Code: MIT.
- Original text/figures: CC BY 4.0.
- Third-party full texts are not redistributed.
- Source metadata and links are stored.
- No secrets in the repository.

## 3. N1.2 minimal acceptance

N1.2 is intentionally small:

1. `data/facts/` minimal export exists.
2. Only `ssh-chain-ed` gets the full template first:
   - natural-language narrative;
   - inline SVG figure;
   - code link;
   - feedback link;
   - same `claim_id` for English and Chinese.
3. After the template passes, copy it to `heisenberg-dmrg`.
4. No new theorem layers.
5. No DMRG/micromagnetics expansion.

## 4. Current self-check snapshot

At the time of this document:

- formal: 21 chapters / 80 theorem IDs / 104 mapped declarations / 80 proved;
- numerical: 8 models / 8 claims / 8 runs / 8 reproductions / 6 source cards;
- site: 68 pages, 0 broken internal links, 0 responsive overflow;
- release: v0.50.0 with Lean, numerical assets, 11 knowledge cards, two-column home/archive, D0 triage, D1 digest, D1.1 translation, D2 feedback + queue, D2.1 privacy/home link, D3 00:30 launchd scheduler;
- GitHub: Issues/Discussions/categories/templates/labels/ruleset/security configured;
- source: `jiyanjiang/loomsciformal` public, CI `verify` passing;
- N1.2 minimal template: `data/facts`, unified feedback index, narrative, inline SVG, code links.

## 5. Stop rule

N1.2, N2.1, N3.2, the C1 Part I/II/III teaching layers, and the SQLite cutover
are complete. The public site is C1-only with an English project portal. Do not add
English content, demagnetization, 2D micromagnetics, or a new paper
reproduction without an explicit scope decision. Source review and the full E1
English human edition remain open.
