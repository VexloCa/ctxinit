# Technical Debt Registry

The single index of **known, accepted technical debt** — shortcuts taken deliberately (or
inherited) and not yet paid down. It answers: *what do we already know is not right, so nobody
"discovers" it as new, and nobody extends it?*

Relationship to the rest of `context/`:

- **Rules** say *don't create new debt*. This registry is the complete, trackable list — each item
  has an id, an area, a severity, and a status.
- **Plans** hold the *paydown plan* when one exists; this registry links to it rather than copying.
- A decision that *accepts* debt should also be an ADR.

## Rules for this file

- **Log debt when you knowingly leave something incomplete or suboptimal** — a missing input, a
  simplified model, a not-yet-extracted component, a silent cap. Prefer logging over a scattered
  `// TODO`.
- **Never extend existing debt.** When you touch code near a listed item, pay it down or leave it
  no worse — don't copy the bad pattern.
- Keep each entry short: what's wrong, why it matters, the intended fix. Deep design goes in a
  plan; this is the index.
- When an item is fixed, mark it `Resolved` with the date (keep the row for history).

## Severity

`high` = correctness/security/data risk · `med` = wrong-but-bounded / UX / maintainability ·
`low` = cosmetic or narrow.

## Registry

| ID | Area | Debt | Severity | Status |
| --- | --- | --- | --- | --- |
| | | *(no entries yet)* | | |

<!-- Per-item detail sections go below, one `### TD-NNN — title` each: what's wrong, why it
matters, the intended fix, and a Resolved note when paid down. -->
