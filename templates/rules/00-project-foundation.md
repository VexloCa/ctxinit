# {{PROJECT_NAME}} Foundation Rules

## What {{PROJECT_NAME}} Is

{{PROJECT_ONE_LINER}}

<!-- Expand to a short paragraph: the surfaces it ships (admin panel / portal / landing / mobile
app / API), who uses each, and where the product source of truth doc lives
(context/docs/product/…). -->

## Approved Stack (do not substitute)

{{SURFACES_TABLE}}
<!-- One row per surface the project HAS, e.g.:
| Surface | Stack |
| --- | --- |
| API | NestJS + TypeScript (strict) · <ORM> · PostgreSQL |
| Web (admin + portal) | Next.js App Router + React + TypeScript (strict) · Tailwind (semantic tokens) · TanStack Query · RHF + Zod |
| Mobile | Flutter · <state mgmt> · shared design-system package |
Database: PostgreSQL is the single datastore — no second database without an ADR. -->

No alternative library for a responsibility this stack already covers, unless the reason is
documented in the plan file and an ADR.

## Engineering Mindset (applies to every task)

1. **Classify before starting**: trivial fix → do it; pattern-following → copy the established
   pattern exactly; design/architectural decision → compare 2–3 approaches in the plan file before
   writing code. Never ship the first idea unexamined for non-trivial work.
2. **One-way doors get rigor**: schema migrations, API response shapes, auth flows, and public
   contracts are hard to reverse — slow down, write alternatives in the plan, record an ADR.
3. **Root-cause discipline**: reproduce → find the cause → check where else the same class of bug
   exists → fix + regression test. Never patch only the symptom site.
4. **Known debt is flagged, not extended**: when you touch code near a listed item in
   `context/debt/`, do not copy the bad pattern — follow the rule, and note the adjacent debt in
   your summary.
5. **Report honestly**: failing tests, skipped verification, and assumptions are stated plainly in
   the task summary.

## Non-Negotiable Rules

- Strict typing at every boundary — no plain JavaScript where TypeScript belongs, no `any` escape
  hatches on public interfaces.
- UI is component-based: reuse before creation, one implementation per capability (rule 01).
- Never call HTTP/SDKs directly from screens or feature components — go through the single API
  client layer (rule 02).
- Client-side validation is UX only; every API endpoint validates its own input (rules 02/05).
- Every non-public endpoint authenticates first and stops on failure (rule 05).
- Every meaningful change updates the matching doc in `context/docs/` in the same task (rule 03).
- New logic that moves money, grants access, or mutates shared data ships with tests (rule 06).
- Known shortcuts are logged in `context/debt/` — a scattered `// TODO` is not a registry entry.

## Commands

<!-- Fill with this repo's real commands once scaffolded, e.g.:
`npm run dev` · `npm run lint` · `npm run typecheck` · `npm test` · db generate/migrate/seed …
Before declaring any task complete: lint, typecheck, and tests pass locally. -->

## Naming Conventions

- Files/folders: `kebab-case`. Components/types `PascalCase`. Hooks `use-*` files exporting `useX`.
- Zod/DTO schemas end in `Schema`/`Dto` and live in the shared validators layer — not inline in
  features (rule 02).
<!-- Extend with project-specific prefixes as they emerge (screen suffixes, id formats, …). -->
