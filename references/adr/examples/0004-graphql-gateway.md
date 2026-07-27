---
id: 0004
title: Adopt a GraphQL gateway in front of the REST services
status: Rejected
date: 2025-06-02
deciders: platform team
tags: [architecture, api]
supersedes: []
superseded_by: []
related: []
---

# 0004 — Adopt a GraphQL gateway in front of the REST services

## Context

Clients were making several REST calls per screen and over-fetching. A GraphQL gateway was proposed to let
clients request exactly what they need in one round trip.

## Decision

**Rejected.** We keep REST with purpose-built aggregation endpoints for the few heavy screens. This ADR is
kept as a record that the option was evaluated and declined, so it isn't re-proposed without new evidence.

## Alternatives considered

- **GraphQL gateway (the proposal)** — declined: adds a schema layer, a new caching model, and N+1 and
  authorization complexity that outweighed the fetch savings at our current scale.
- **Per-screen REST aggregation endpoints (chosen instead)** — solves the specific over-fetching screens
  without a new runtime and query language.

## Consequences

- No new gateway to operate; the known over-fetching screens get targeted aggregation endpoints.
- Revisit only with concrete evidence (many more clients, or genuinely graph-shaped access) — record that
  as a new ADR that supersedes this one.

## Links

- Related ADRs: [[0002-hexagonal-architecture-for-integrations]]
