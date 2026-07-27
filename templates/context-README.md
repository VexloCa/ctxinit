# `context/` — {{PROJECT_NAME}}'s knowledge hub

Everything an agent or developer needs to understand *and reason about* this codebase lives here, in
**one place, with no duplicate copies**. If you're starting a task, start here.

```
context/
├── README.md      ← you are here — the map of the map
├── rules/         ← binding engineering rules 00–06 (the standing law)
├── docs/          ← durable technical reference (how the system works now)
├── plans/         ← working plans, one per task (in-flight memory)
├── decisions/     ← ADR log (WHY it works this way + supersede chains)
├── debt/          ← technical-debt registry (known shortcuts, don't extend)
└── map.md         ← "where is it" structural index of the whole repo
```

## The kinds of knowledge (and the one rule)

**Each kind of knowledge has exactly one home; content is never duplicated between them.**

| Folder | Answers | Nature |
| --- | --- | --- |
| [`rules/`](./rules) | *What must I always do?* | Standing law — always in force |
| [`docs/`](./docs) | *How does this work today?* | Reference — updated in the same task as the code (rule 03) |
| [`plans/`](./plans) | *What am I building right now?* | Working memory — per task (rule 04) |
| [`decisions/`](./decisions) | *Why is it this way? What did it replace?* | Case law — durable rationale |
| [`debt/`](./debt) | *What do we already know isn't right?* | Known accepted shortcuts — log, never extend |

If you're about to write a new markdown file, first check whether an existing file already owns the
topic and extend it instead.

## Start-of-task checklist

1. **Orient** — read the `docs/` file for your task area; check `map.md` for where things live.
2. **Resuming?** — read the plan in [`plans/`](./plans) and continue it, don't re-plan.
3. **Reversing or re-deciding something non-trivial?** — check [`decisions/`](./decisions) for an
   existing ADR first. Follow it, or supersede it explicitly.
4. **Classify** the task (rule 00) and apply the matching rigor.
5. **Record as you go** — update the matching `docs/` file, the plan, `.env.example`; and if you
   made a real architectural call, record an ADR.

## Recording a decision

Made an architectural call — a schema shape, an API contract, an auth model, a stack choice, an IA
decision? Record it so it isn't forgotten or silently reversed: ask your AI coding assistant to
record it (the ctxinit skill, if installed, numbers the ADR, fills `decisions/template.md`, flags
any conflicting prior ADR, and regenerates the index), or run its CLI directly —
`python3 <ctxinit-dir>/scripts/adr.py new "..." --dir context/decisions`. Same skill also answers
*"why did we decide X"* and handles superseding an old decision with a new one.

## How agent tools find this (single-source law)

There is **one canonical source**; each agent references it rather than keeping a copy:

- **Claude Code** — `CLAUDE.md` points here and imports `@context/rules/*`.
- **Codex** (and other AGENTS.md readers) — `AGENTS.md` references `context/rules/` by path.
- **Cursor** — `.cursor/rules/*.mdc` are thin stubs that reference `context/rules/*`.

Edit a rule **once**, in `context/rules/`, and every agent sees the change. If you are an AI agent
generating your own instruction file for this repo: **create a pointer to `context/` — never paste
its contents into your file.** Copies drift, and drift is the failure mode this layout exists to
prevent.
