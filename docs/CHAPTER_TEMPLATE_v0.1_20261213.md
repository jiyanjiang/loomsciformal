# LoomSci Formal — chapter template v0.1

Date: 2026-12-13
Status: frozen for the E1 Part I pilot.

## Front matter

```yaml
---
schema: loomsci.formal.chapter.v1
chapter_id: cm-example
slug: example
mechanism_ref: mechanisms/cm-example.json
lang: en
title: Example chapter
subtitle: One sentence that names the result
part: 1
part_title: Part title
order: 1
reading_minutes: 15
prerequisites: []
translation_status: source
updated_at: 2026-12-13
node_refs: []
---
```

## Required sequence

```markdown
## What this chapter asks

One paragraph. End with the question the chapter answers.

## Learning objectives

After this chapter, a reader should be able to:

1. ...
2. ...
3. ...

## Prerequisites

- ...
- ...

## Physical picture

Why this model, why these assumptions, and what is deliberately excluded.

## Definitions

:::definition
id: def-example
lean_target: LoomSciPhys/Example.lean
---
The definition, with every symbol fixed.
:::

## Theorems

:::theorem
id: thm-example
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Example.lean
lean_target: LoomSciPhys/Example.lean
assumptions:
  - ...
dependencies:
  - def-example
source_refs:
  - ...
---
**Statement.** ...

**Proof sketch.** ...
:::

## Exercises

1. **Check.** ...
2. **Derive.** ...
3. **Extend.** ...

## What this does not claim

- ...
- ...
```

## Book-level additions

A chapter that belongs to a part should also have:

- a link to the part landing page;
- a link to the part's problem set;
- a link to the part's lab, if one exists;
- a one-sentence "where this leads next" transition.

## Figure contract

If the chapter has a figure, add:

```html
<p class="formal-small"><b>How to read:</b> ...</p>
```

The sentence must name the literature value, the computed value, the units, and
any visual offset used only for visibility.

## Status block

End the chapter with a status table:

```text
formal_status
statement_audit
source_review_status
numerical_status
reproduction_status
evidence_status
```

Do not collapse these fields into a single badge.
