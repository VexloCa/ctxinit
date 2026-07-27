---
id: 0003
title: The URL owns shareable view state; ephemeral UI state does not
status: Accepted
date: 2025-04-18
deciders: frontend team
tags: [frontend, state]
supersedes: []
superseded_by: []
related: []
---

# 0003 — The URL owns shareable view state; ephemeral UI state does not

## Context

List and dashboard screens have filters, pagination, and sorting that users expect to survive a refresh and
to be shareable by pasting the link. Kept in component state, those are lost on reload and cannot be shared.
But not everything belongs in the URL — modal open state, tokens, and preferences must not leak into it.

## Decision

State that changes what the user sees and should survive refresh/share lives in the **URL** (filters,
pagination, sorting, deep-linkable tabs), with typed parsers. Ephemeral UI state (modals, transient
selections), secrets/PII, and user preferences never go in the URL.

## Alternatives considered

- **Keep all view state in a client store** — rejected: not shareable, not refresh-durable.
- **Put everything, including modal state, in the URL** — rejected: pollutes links and risks PII in URLs.

## Consequences

- Shareable links "just work"; a clear rule for where each piece of state lives.
- Requires typed URL parsing at each screen — a small, repeatable cost.

## Links

- Related ADRs: [[0002-hexagonal-architecture-for-integrations]]
