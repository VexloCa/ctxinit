# Data, Forms, and State Rules

## The data path (web + mobile)

Screen → hook → **single API client** → HTTP → API. Never `fetch`/`axios`/`http` directly in a
screen, page, or widget. The API client is one module: base URL, auth header injection, error
normalization — all in one place.

- **Server state** lives in the query layer (TanStack Query on web; the repository layer on
  Flutter) with a central query-key factory — never copy server data into a global store.
- **Global client state** is rare and counted: keep the number of stores small and deliberate
  (record the list here); everything else is local state or URL state.
- **Shareable UI state** (filters, tabs, pagination) belongs in the URL, not in a store.

## Forms and validation

- One form library per surface (web: React Hook Form + Zod resolvers), one pattern per form —
  don't hand-roll form state.
- **Schemas are shared, not duplicated**: Zod/DTO schemas live in the shared validators layer and
  are imported by both the form and the API route. Feature-inline schemas are debt.
- Client-side validation is UX. The API validates every body/param/query itself (rule 05) —
  the two validations come from the same shared schema so they can't disagree.

## Database (PostgreSQL)

- One datastore. Schema lives in the ORM's schema folder (domain files behind one barrel);
  migrations are **generated** and committed, never hand-edited, never run ad hoc.
- Every tenant-scoped table carries the tenant column, and every query filters on it **in the
  query** (rule 05) — never fetch-then-filter.
- Derive, don't store, computed financial/aggregate state unless an ADR says otherwise —
  stored copies drift from their inputs.

## Money and precision

If the project handles money: amounts are integers in minor units (or `numeric` in Postgres) —
never floats; currency is explicit; rounding rules are documented in `context/docs/` and tested.
