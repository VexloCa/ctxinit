# Decision Log (ADRs)

Durable record of the significant decisions in this project — what was decided, why, the
alternatives, and which decisions supersede which. One decision per file (`NNNN-slug.md`).
To change a decision, add a *new* ADR that supersedes the old one; never rewrite history.

The tables below are generated — run `adr.py index` after edits; do not hand-edit between the
markers.

## Status legend

| Status | Meaning |
| --- | --- |
| **Proposed** | Drafted, not yet ratified. Not binding. |
| **Accepted** | In force — this is how we do it. |
| **Rejected** | Considered and decided against. |
| **Superseded** | Overturned by a later ADR (see `superseded_by`). |
| **Deprecated** | No longer relevant; not directly replaced. |

## Index

<!-- ADR-INDEX:START -->
| ID | Decision | Status | Tags |
| --- | --- | --- | --- |
| [0001](./0001-use-postgresql-as-the-primary-datastore.md) | Use PostgreSQL as the primary datastore | **Superseded** | data, architecture |
| [0002](./0002-hexagonal-architecture-for-integrations.md) | Isolate third-party integrations behind ports and adapters | Accepted | architecture, integrations |
| [0003](./0003-url-owns-shareable-view-state.md) | The URL owns shareable view state; ephemeral UI state does not | Accepted | frontend, state |
| [0004](./0004-graphql-gateway.md) | Adopt a GraphQL gateway in front of the REST services | **Rejected** | architecture, api |
| [0005](./0005-adopt-a-distributed-sql-store.md) | Adopt a distributed SQL store for the write path | Accepted | data, architecture, scale |

_Next free ID: **0006**._
<!-- ADR-INDEX:END -->

## Supersede chains

<!-- ADR-CHAINS:START -->
- `0005` supersedes `0001` — Adopt a distributed SQL store for the write path
<!-- ADR-CHAINS:END -->
