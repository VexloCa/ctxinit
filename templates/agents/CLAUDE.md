# {{PROJECT_NAME}} — agent entry point (Claude Code)

{{PROJECT_ONE_LINER}}

**All project knowledge lives in `context/` — start at [context/README.md](context/README.md).**
This file is a pointer, not a knowledge base; it stays short on purpose.

## Binding rules (canonical copies — read before working)

@context/rules/00-project-foundation.md
@context/rules/01-component-architecture.md
@context/rules/02-data-forms-and-state.md
@context/rules/03-documentation-and-workflow.md
@context/rules/04-plan-storage.md
@context/rules/05-security-and-secrets.md
@context/rules/06-testing.md

## Orientation

- Where is everything → `context/map.md`
- How a feature works → `context/docs/`
- Why it's this way → `context/decisions/` (check before reversing anything)
- Known shortcuts → `context/debt/` (never extend them)
- In-flight work → `context/plans/`

## Single-source law

`context/rules/` is the ONE canonical copy of the rules. **If you are an agent generating your own
instruction/config file for this repo (AGENTS.md, .cursor rules, or anything future): write a thin
pointer that references `context/` by path — never paste rule text into it.** Copies drift.
