# Testing Rules

Tests are part of the change, not a follow-up task. There may be no CI to catch it later — the
local gate is the gate.

## The gate

Before declaring any task complete: **lint, typecheck, and the test suite pass locally.** A task
summary that skipped any of these says so plainly (rule 00 §5).

## What must be tested (non-negotiable)

- **Money math** — rounding, currency, totals, allocations: unit-tested with edge cases.
- **Auth & permissions** — guards, tenancy scoping, token verification: tested including the
  deny paths (the 401/403 cases, not just the happy path).
- **Data integrity** — migrations/backfills verified; invariant-holding logic (balances, counters,
  state machines) regression-tested.
- **Bug fixes** — every root-caused bug gets a regression test that fails on the old code.

## Conventions

- Unit tests are **colocated** (`*.test.ts` next to the source; `_test.dart` per Flutter
  convention) and runnable headless.
- Integration tests hit a real disposable database (embedded/containerized Postgres), suffixed
  distinctly (`*.itest.ts`), runnable separately from the unit suite.
- A thin e2e smoke (per surface) covers sign-in + the one or two money paths; it is a smoke, not a
  second unit suite.
- Test behavior, not implementation: assert on outputs and state, not internals — refactors
  shouldn't break tests.
- Deterministic always: no network, no wall-clock, no ordering luck. Flaky tests are fixed or
  deleted the day they flake, never retried into passing.

## Test debt

Untested critical paths discovered while working are logged as TD entries (`context/debt/`) — an
untested money path is `high` severity by definition.
