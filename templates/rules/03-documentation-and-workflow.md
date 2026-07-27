# Documentation and Workflow Rules

## The law

**A change without its doc update is an incomplete change.** Every meaningful task updates the
matching file in `context/docs/` in the same task — not "later". Docs describe the system *as it is
now*; history lives in git and ADRs, not in doc prose.

## Where knowledge goes (never duplicate between homes)

| You produced… | It goes in… |
| --- | --- |
| how a feature/module now works | `context/docs/<area>/…` (extend the owning file; new file only if no file owns the topic) |
| a task plan, options, progress | `context/plans/<task>.md` (rule 04) |
| an architectural decision + why | `context/decisions/NNNN-….md` (ADR) |
| a known shortcut you're leaving | `context/debt/README.md` (TD entry) |
| where a thing lives in the repo | `context/map.md` (via `/ctxinit --sync`) |
| a new shared component | `context/docs/components/<component>.md` (rule 01) |

## Task-area → doc table

<!-- Maintain this lookup so agents know which doc to read/update per task area, e.g.:
| Task touches… | Read/update |
| --- | --- |
| auth, sessions | docs/architecture/auth.md |
| database schema | docs/architecture/database.md |
-->

## Workflow per task

1. Read the relevant doc + plan before coding (start-of-task checklist in `context/README.md`).
2. Non-trivial work gets a plan file first (rule 04).
3. Ship code + tests + doc update + `.env.example` additions together.
4. Big call made? ADR. Shortcut left? Debt entry. Structure changed materially? Suggest
   `/ctxinit --sync`.
5. Task summary states what was verified and what wasn't.
