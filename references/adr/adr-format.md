# ADR format specification

The conventions the skill and CLI enforce. Kept small on purpose — an ADR is a short record, not a design
doc.

## File

- One decision per file, named `NNNN-kebab-slug.md`, where `NNNN` is a four-digit, zero-padded, strictly
  increasing id (`0001`, `0002`, …). Ids are never reused, even after a decision is superseded.
- Files live in one log directory (default `docs/decisions/`) alongside an index `README.md`.

## Frontmatter

```yaml
---
id: 0007                # four-digit string, matches the filename prefix
title: Short imperative phrase — the decision, not the problem
status: Accepted        # see lifecycle below
date: 2026-07-22        # ISO date the decision was made / status last changed
deciders: platform team # who made the call (a person, role, or "owner")
tags: [data, security]  # lowercase topic tags for filtering
supersedes: []          # ids this ADR overturns, e.g. [0003]
superseded_by: []       # filled in automatically when a later ADR overturns this one
related: []             # non-superseding links to other ADR ids
---
```

The parser is deliberately simple (flat keys; lists in `[a, b]` form) so no YAML library is needed. Keep
values on one line.

## Status lifecycle

```
Proposed ──accept──▶ Accepted ──replace──▶ Superseded
   │                    │
   └──decline──▶ Rejected└──retire──▶ Deprecated
```

| Status | Meaning | Binding? |
| --- | --- | --- |
| **Proposed** | Drafted, awaiting ratification (often an owner sign-off). | No |
| **Accepted** | In force. This is how we do it. | **Yes** |
| **Rejected** | Evaluated and declined. Kept so it isn't re-proposed without new evidence. | No |
| **Superseded** | Overturned by a later ADR; see `superseded_by`. Kept for its history. | No |
| **Deprecated** | The thing it governed is gone; not directly replaced. | No |

Only **Accepted** ADRs are binding. Two live `Accepted` ADRs must never contradict each other — that is the
condition the supersede flow exists to prevent.

## Sections (body)

1. **Context** — what forced a decision; the constraints and pressures at the time. Facts, not the
   conclusion.
2. **Decision** — the choice, stated actively ("We do X").
3. **Alternatives considered** — each rejected option and *why it lost*. A decision with no rejected
   alternative is usually a fact, not a decision.
4. **Consequences** — what it makes easy/hard, and the failure mode it prevents.
5. **Links** — code, docs, issues/PRs, and related ADRs via `[[NNNN-slug]]`.

## The index README

The log's `README.md` carries a status legend and two auto-generated blocks. Never hand-edit between the
markers — run `adr.py index`.

```markdown
## Index

<!-- ADR-INDEX:START -->
<!-- ADR-INDEX:END -->

## Supersede chains

<!-- ADR-CHAINS:START -->
<!-- ADR-CHAINS:END -->
```

`adr.py init` writes this scaffold; `adr.py index`, `new`, and `status` regenerate both blocks (and the
"Next free ID" line) from the ADR files, so the index can never drift from reality.
