# {{PROJECT_NAME}} — Project Map

Auto-generated structural map of the repository. Purpose: let an agent (human or LLM) get oriented
**without re-scanning the whole tree** — a pure snapshot of where things live, not a judgment on
the structure.

Do not duplicate the *content* of `context/docs/*.md` here — this is a **where-is-it** index, not a
knowledge base. For what a feature does, follow the pointers into `context/docs/`. For engineering
rules, see `context/rules/*` (the single canonical copy).

Regenerate with `/ctxinit --sync` when the structure changes materially (new route group, new
module, schema reshape, …).

Last generated: {{DATE}}

---

## 1. Top-level layout

```
{{TOP_LEVEL_TREE}}
```

<!-- --sync fills the sections below per app: -->

## 2. Routes / screens (per app)

## 3. API surface (grouped by domain)

## 4. Data layer (schema, migrations)

## 5. Shared components (by layer — details in rule 01's registry)

## 6. Scripts and tooling
