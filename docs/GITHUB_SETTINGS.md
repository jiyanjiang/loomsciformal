# GitHub repository settings

Repository: `jiyanjiang/loomsciformal`

## Already enabled

- public visibility;
- Issues;
- Discussions;
- MIT license;
- default branch `main`.

## Required manual settings

GitHub does not expose a public API/GraphQL mutation to create Discussion
categories. Create these in **Settings → General → Features → Discussions**:

| Category | Format | Answerable | Description |
|---|---|---|---|
| Formal Q&A | Q&A | yes | Questions about definitions, statements, and proofs |
| Corrections | Open | no | Errors, ambiguous statements, missing assumptions |
| Numerical reproduction | Open | no | Runs, convergence, environments, reproduction attempts |
| Source requests | Open | no | Papers, datasets, DOI/arXiv/PubMed suggestions |
| General | Open | no | Open-ended discussion |

Keep the default `Announcements` category if desired.

## Recommended repository settings

- Homepage: `https://www.loomsci.com/formal/`
- Topics: `condensed-matter`, `magnetism`, `lean4`, `formal-methods`,
  `computational-physics`, `dmrg`, `tensor-networks`, `reproducible-research`,
  `open-science`
- Wiki: disabled
- Projects: disabled unless actively used
- Pages: disabled; the site is deployed from `loomsci_com`
- Require the `verify` workflow on `main`
- Disable force pushes to `main`
- Enable secret scanning and push protection
- Enable Dependabot alerts for GitHub Actions
- Actions permissions: read-only by default; release workflow has
  `contents: write`

## Labels

The `labels` workflow creates the custom labels from `.github/labels.yml`.
It runs on pushes to `main` that touch that file, or manually via
**Actions → labels → Run workflow**.

## Release assets

The `release` workflow creates a GitHub Release for any pushed `v*` tag and
uploads:

```text
dist/formal/artifacts/loomsciformal-lean-<version>.tar.gz
dist/formal/artifacts/loomsciformal-numerics-<version>.tar.gz
```

## Feedback model

- Issues: structured, actionable feedback with prefilled page metadata.
- Discussions: open-ended questions and method discussion.
- Each page should expose a stable `feedback_id` (N1.2 work).
- Site rendering bugs stay in `loomsci_com`.
