---
id: 0001
title: Use PostgreSQL as the primary datastore
status: Superseded
date: 2025-02-10
deciders: platform team
tags: [data, architecture]
supersedes: []
superseded_by: [0005]
related: []
---

# 0001 — Use PostgreSQL as the primary datastore

## Context

The product's core data is relational and transactional (accounts, orders, ledger entries). We needed one
primary datastore to design the schema, access patterns, and consistency guarantees around, rather than
spreading data across stores with different guarantees.

## Decision

Use **PostgreSQL** as the single primary datastore, accessed through one ORM/query layer with migrations in
version control.

## Alternatives considered

- **A document database** — rejected: the data is relational and needs transactions and foreign keys;
  modeling it as documents pushes integrity into application code.
- **Polyglot persistence from day one** — rejected: premature; two consistency models before we had scale
  problems to justify them.

## Consequences

- One consistency model; joins and transactions are available where the domain needs them.
- Tenancy/ownership scoping is enforced once, in queries.
- (Superseded 2025-11-30 — see [[0005-adopt-a-distributed-sql-store]] once write throughput outgrew a
  single primary.)

## Links

- Related ADRs: [[0005-adopt-a-distributed-sql-store]]
