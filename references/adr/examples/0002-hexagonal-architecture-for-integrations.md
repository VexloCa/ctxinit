---
id: 0002
title: Isolate third-party integrations behind ports and adapters
status: Accepted
date: 2025-03-04
deciders: platform team
tags: [architecture, integrations]
supersedes: []
superseded_by: []
related: []
---

# 0002 — Isolate third-party integrations behind ports and adapters

## Context

Several features call external services (payments, email, storage). Calling their SDKs directly from
feature code spread vendor-specific details everywhere, made the code hard to test, and turned a vendor
swap into a large refactor.

## Decision

Every external dependency is reached through a **port** (an interface the app owns), implemented by an
**adapter** in one place. Feature code depends on the port, never the vendor SDK. Tests use fake adapters.

## Alternatives considered

- **Call SDKs directly where needed** — rejected: vendor lock-in scattered across the codebase; untestable
  without live services.
- **A generic "integration service" god-module** — rejected: it becomes a dumping ground with no clear
  ownership per dependency.

## Consequences

- A vendor swap touches one adapter, not the whole codebase; features are testable with fakes.
- Slightly more indirection per new integration (define the port first) — an accepted, bounded cost.

## Links

- Related ADRs: [[0003-url-owns-shareable-view-state]]
