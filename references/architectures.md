# House architectures

Defaults ctxinit recommends per surface. They are opinions with reasons — a user's explicit choice
always wins, but every departure is recorded in ADR 0001 so the "why" survives the conversation.

## Per-surface defaults

| Surface | Stack | Why this default |
| --- | --- | --- |
| Mobile app | **Flutter** (Dart) | One codebase for iOS+Android, mature widget system that fits the component-based law, strong testing story (`flutter test`, widget tests). |
| API / backend | **NestJS** (TypeScript, strict) | Modular architecture (modules/controllers/providers) maps 1:1 to the rules' layering; first-class DI makes services testable; decorators give uniform guards (auth-first) and pipes (validation-first). |
| Landing / marketing | **Next.js** (App Router, TypeScript) | SSG/ISR for SEO and speed; same React component system as the panel → shared UI knowledge. |
| Admin panel / client portal | **Next.js** (App Router, TypeScript) | App Router route groups per area; server components where useful; one component library shared across all web surfaces. |
| Database | **PostgreSQL** | One relational datastore for everything. No second database (Mongo, etc.) without an ADR proving Postgres can't do it — jsonb usually can. |

## Standard companions (recommend, don't force)

- **Web (Next.js):** Tailwind CSS with semantic CSS-variable tokens · shadcn/ui-style base
  components + cva variants + `cn()` · TanStack Query + a single API client + `queryKeys` factory ·
  React Hook Form + Zod (schemas shared with the API when possible) · Zustand only for genuinely
  global client state (few stores, counted) · nuqs for shareable URL state.
- **API (NestJS):** class-validator/Zod DTO validation at the edge · a typed ORM on Postgres
  (Drizzle or Prisma — pick one, record it) · migrations generated, never hand-edited · one config
  module over scattered `process.env` reads.
- **Flutter:** feature-first folder layout · a small design-system package (tokens + base widgets)
  every screen consumes · Riverpod or Bloc (pick one, record it) · repository layer over a single
  API client — screens never call HTTP directly.
- **Testing everywhere:** Vitest/Jest for TS, `flutter test` for Dart — see rule 06.

## Repo layouts

### Monorepo (default)

```
{{project}}/
├── apps/
│   ├── api/          # NestJS
│   ├── web/          # Next.js — portal and/or admin (route groups per area)
│   ├── landing/      # Next.js — marketing (separate app only if deploy cadence differs)
│   └── mobile/       # Flutter
├── packages/         # shared TS: ui/, config/, validators/ (Zod schemas shared web↔api)
└── context/          # THE knowledge hub — one per monorepo, at the root
```

Small projects: admin + portal + landing can start as route groups in one `apps/web` and split
later — record the split-trigger in ADR 0001. Don't create an app folder for a surface the project
doesn't have.

### Multi-repo

Each repo gets its own `context/` (rules tailored to that surface only), plus a designated **family
root** repo whose `context/docs/architecture/` holds the cross-repo picture (system diagram, API
contracts, shared conventions). Each satellite repo's `context/README.md` links to the family root.

## When the user overrides

Accept, adapt the rule templates to the chosen stack (the *laws* — component reuse, auth-first,
validation-first, testing, debt logging — are stack-independent; only the named tools change), and
write ADR 0001 with the house default listed as the rejected alternative and the user's reason.
