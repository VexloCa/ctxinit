# Plan Storage Rules

Plans are the project's **working memory**: they let a task survive a context window, a handoff, or
a week's pause without re-planning.

- One plan per task: `context/plans/<kebab-case-task-name>.md`, in English.
- Create the plan **before** coding for anything non-trivial (rule 00 classification). For
  design/architectural work the plan holds the 2–3 compared approaches and the pick's rationale.
- **Resuming a task = read its plan and continue it.** Don't re-plan from scratch; append.
- Keep plans honest as you go: decisions made, steps done, steps remaining, surprises found.
- A plan is working memory, not documentation: when the task ships, durable knowledge graduates to
  `context/docs/` (and an ADR if a real call was made). The plan file stays as history — don't
  retro-edit it into a doc.
- Dates in plans are absolute (YYYY-MM-DD), never "yesterday"/"next week".

## Plan skeleton

```markdown
# <Task title>
Status: planning | in-progress | shipped · Started: YYYY-MM-DD

## Goal
## Approaches considered   (design tasks only — 2–3 options + why the winner won)
## Steps
- [ ] …
## Decisions & surprises
## Verification
```
