# Decision Log (ADRs)

The **Architecture Decision Record** log — the durable answer to two questions projects forget:

1. *Why was this decided this way?* — so a teammate (or a future agent) doesn't re-litigate a
   settled choice or reverse it without knowing what it cost.
2. *Did a later decision overturn an earlier one?* — the **supersede chain** makes contradictions
   explicit instead of leaving two live decisions that quietly disagree.

Each decision is one file: `NNNN-slug.md`, from [`template.md`](./template.md). Records are
immutable in spirit — you don't rewrite history; you add a *new* ADR that supersedes the old one
and mark the old one `Superseded`.

## What deserves an ADR

Schema shapes, API contracts, auth models, stack/library choices, information-architecture calls,
anything with rejected alternatives. A decision with no rejected alternatives is usually a fact,
not a decision.

## Index

| ID | Title | Status | Date |
| --- | --- | --- | --- |
| 0001 | Initial stack and repo shape | Accepted | {{DATE}} |
