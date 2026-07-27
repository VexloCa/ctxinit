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

## Recording one

Ask your AI coding assistant to record it (it resolves the CLI via the ctxinit skill automatically),
or run the CLI directly if you have the ctxinit skill installed — both keep this file in sync:

```bash
python3 <path-to-ctxinit-skill>/scripts/adr.py new "Adopt X for Y" \
  --status Accepted --tags data,architecture --dir context/decisions
```

## Status legend

| Status | Meaning |
| --- | --- |
| **Proposed** | Drafted, not yet ratified. Not binding. |
| **Accepted** | In force — this is how we do it. |
| **Rejected** | Considered and decided against. |
| **Superseded** | Overturned by a later ADR (see `superseded_by`). |
| **Deprecated** | No longer relevant; not directly replaced. |

The tables below are **generated** — run `python3 scripts/adr.py index` after any manual edit; never
hand-edit between the markers.

## Index

<!-- ADR-INDEX:START -->
<!-- ADR-INDEX:END -->

## Supersede chains

<!-- ADR-CHAINS:START -->
<!-- ADR-CHAINS:END -->
