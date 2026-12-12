# Contributing

## Feedback routes

- **Corrections, numerical issues, source requests:** GitHub Issues in this repository.
- **Open questions and method discussion:** GitHub Discussions.
- **Website rendering/deployment bugs:** Issues in `jiyanjiang/loomsci_com`.

Each page has a stable `feedback_id`. Include it, the release version, and any
relevant `claim_id`, `run_id`, or `source_id`.

## What counts as evidence

Keep these axes separate:

- `formal_status`: Lean proof state;
- `numerical_status`: derived from run records;
- `reproduction_status`: paper/figure/table comparison;
- `source_review_status`: literature review;
- `evidence_status`: physical evidence.

A numerical pass is not a proof. A proof is not a physical confirmation.

## Numerical contributions

A numerical claim must include:

- a deterministic run manifest;
- code commit and environment;
- parameters, units, seeds, and convergence information;
- output hashes;
- validation against an analytic result, formal result, independent method,
  or a digitized paper target.

Do not hand-write `numerical_status: passed`.

## Source contributions

Use arXiv, DOI, OpenAlex, or PubMed identifiers where possible. Do not commit
full texts that you do not have the right to redistribute. Prefer metadata,
abstracts, links, and small digitized comparison data.

## Code contributions

- Keep the formal and numerical environments separate.
- Add tests for new numerical methods.
- Run `scripts/verify.sh` and the relevant numerical tests.
- Do not run arbitrary code from issues or pull requests without review.
