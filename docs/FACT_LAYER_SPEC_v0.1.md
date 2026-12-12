# LoomSci Formal fact layer v0.1

Status: design note. No schema migration is performed by this document.

## 1. The problem

The project has English and Chinese human editions. A naive bilingual design
would duplicate facts:

```text
English theorem table
Chinese theorem table
English numerical run
Chinese numerical run
```

That is wrong. Facts must exist once. Languages are views.

## 2. Three layers

### Fact / evidence layer

Language-neutral, machine-readable records with stable IDs:

```text
model_id
claim_id
theorem_id
mechanism_id
run_id
source_id
reproduction_id
```

A fact record contains:

- IDs and references;
- assumptions and scope;
- status axes;
- links to Lean declarations, runs, sources, and artifacts;
- hashes and provenance.

It does **not** require one canonical human-language paragraph. When a prose
statement is needed, English is the canonical editorial text, but it is a
rendering of the claim, not a second fact.

### Abstraction / schema layer

JSON Schemas and the evidence ontology define what a fact is:

```text
schemas/model.schema.json
schemas/claim.schema.json
schemas/numerical-run.schema.json
schemas/reproduction.schema.json
```

This is the "abstract layer": not prose, not HTML, but typed relations.

### Presentation layer

- `content/en/` — English human narrative;
- `content/zh/` — C1 Chinese overlays;
- HTML pages — generated views;
- `data/en/` — English agent view for backward compatibility;
- `data/facts/` — canonical language-neutral export (planned).

## 3. Target layout

```text
library/                 source records for numerical facts
content/en/              English narrative
content/zh/              C1 overlays, keyed by stable IDs
data/facts/              generated canonical fact export
data/en/                 generated English view
```

`/formal/data/facts/` should become the first agent entry. The existing
`/formal/data/en/` remains available during migration.

Planned fact export:

```text
data/facts/index.json
data/facts/theorems.json
data/facts/mechanisms.json
data/facts/library/index.json
data/facts/library/models.json
data/facts/library/claims.json
data/facts/library/runs.json
data/facts/library/sources.json
data/facts/library/reproductions.json
```

## 4. Language handling

- IDs and statuses are language-neutral.
- English and Chinese pages must resolve to the same claim/run/theorem IDs.
- Chinese overlays never create new theorem IDs or run IDs.
- Human prose may differ; facts may not.
- Tests compare counts, IDs, and status axes across views.

## 5. Migration order

1. Add a fact export generator that reads existing `data/en` and `library/`.
2. Write `data/facts/` without changing the current site.
3. Add `llms.txt` instruction: read `data/facts` first, then `data/en` for
   English narrative.
4. Migrate page generation to consume fact records plus localized overlays.
5. Eventually make `data/en` a pure projection of `data/facts`.

## 6. Non-goals

- Do not duplicate numerical runs per language.
- Do not translate IDs.
- Do not let the Chinese edition create a separate truth.
- Do not put language-specific prose in the fact layer.
