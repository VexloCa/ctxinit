---
id: NNNN
title: <title>
status: Proposed        # Proposed | Accepted | Rejected | Superseded | Deprecated
date: YYYY-MM-DD        # date the decision was made / status last changed
deciders: <who decided>
tags: []                # e.g. [architecture, data, security]
supersedes: []          # ids this ADR overturns, e.g. [0007]
superseded_by: []       # filled in when a later ADR overturns this one
related: []             # non-superseding links to other ADR ids
---

# NNNN — <title>

## Context

What forced a decision here? The situation, constraints, and pressures at the time — enough that someone
who wasn't in the room understands *why a choice was even necessary*. State facts, not the conclusion.
Use absolute dates.

## Decision

The choice, stated plainly and actively: "We do X." One short paragraph. Name the rule/doc/code that now
enforces it, if any.

## Alternatives considered

- **<Option B>** — why it lost.
- **<Option C>** — why it lost.

(A decision with no rejected alternatives is usually a fact, not a decision — reconsider whether it belongs
in the log.)

## Consequences

What this makes easy, what it makes hard, and what future work it commits us to or forecloses. Include the
failure mode this decision exists to prevent, if any.

## Links

- Code / doc / issue / PR: …
- Related ADRs: [[NNNN-slug]]
