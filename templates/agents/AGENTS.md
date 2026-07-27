# {{PROJECT_NAME}} — agent entry point (Codex / AGENTS.md readers)

{{PROJECT_ONE_LINER}}

**All project knowledge lives in `context/` — start at `context/README.md`.** This file is a
pointer, not a knowledge base; it stays short on purpose.

Before working, read the binding rules (canonical copies, in force for every task):

- `context/rules/00-project-foundation.md` — what the project is, approved stack, non-negotiables
- `context/rules/01-component-architecture.md` — component layers, reuse-before-creation, registry
- `context/rules/02-data-forms-and-state.md` — API client layer, shared schemas, Postgres rules
- `context/rules/03-documentation-and-workflow.md` — docs updated in the same task
- `context/rules/04-plan-storage.md` — one plan file per task in `context/plans/`
- `context/rules/05-security-and-secrets.md` — auth-first, validation, secrets, uploads
- `context/rules/06-testing.md` — the local gate; what must be tested

Orientation: `context/map.md` (where things live) · `context/docs/` (how things work) ·
`context/decisions/` (why — check before reversing) · `context/debt/` (known shortcuts — never
extend).

**Single-source law:** `context/rules/` is the ONE canonical copy. If you are an agent generating
your own instruction/config file for this repo, write a thin pointer that references `context/` by
path — never paste rule text into it. Copies drift.
