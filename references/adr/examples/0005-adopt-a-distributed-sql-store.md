---
id: 0005
title: Adopt a distributed SQL store for the write path
status: Accepted
date: 2025-11-30
deciders: platform team
tags: [data, architecture, scale]
supersedes: [0001]
superseded_by: []
related: []
---

# 0005 — Adopt a distributed SQL store for the write path

## Context

Write throughput and storage on the single PostgreSQL primary from [[0001-use-postgresql-as-the-primary-datastore]]
outgrew comfortable headroom: vertical scaling was near its ceiling and failover windows were painful. We
still need SQL semantics and transactions — a document store was never on the table.

## Decision

Move the primary write path to a **distributed, PostgreSQL-compatible SQL store** with horizontal scaling
and built-in replication, keeping the same SQL access layer and migration workflow. This **supersedes
[[0001-use-postgresql-as-the-primary-datastore]]**.

## Alternatives considered

- **Keep scaling the single primary vertically + read replicas** — rejected: replicas don't help write
  throughput, and the vertical ceiling was the actual limit.
- **Shard PostgreSQL manually at the application layer** — rejected: re-implements what a distributed SQL
  engine already provides, with more failure modes.

## Consequences

- Horizontal write scaling and simpler failover; the SQL access layer and migrations are largely unchanged.
- New operational surface (a distributed cluster) to learn and monitor.
- ADR 0001 is now `Superseded`; its context explains why the single primary was right at the time.

## Links

- Related ADRs: [[0001-use-postgresql-as-the-primary-datastore]]
