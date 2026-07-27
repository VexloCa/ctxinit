# ctxinit

Initializes a project's engineering foundation: a single-source **`context/` knowledge hub**
(binding rules, security law, component-architecture law, docs, plans, an ADR decision log, a
technical-debt registry, a repo map) plus thin agent entry-point files (`CLAUDE.md`, `AGENTS.md`,
`.cursor/rules/*.mdc`) that **reference** the hub instead of copying it.

Modeled on a knowledge-hub design proven on a real production codebase, genericized for any
project.

## Why

Most projects end up with the same rules explained three different ways: once in `CLAUDE.md`, once
in `.cursorrules`, once in someone's head. They drift. ctxinit sets up **one canonical source**
(`context/rules/`) and makes every AI coding tool point at it instead of holding its own copy — so
editing a rule once updates it everywhere, for every agent, forever.

## What it works with

The `context/` hub itself is plain markdown — no tool lock-in. ctxinit generates a dedicated,
correctly-shaped entry point for each of the three major AI coding tools, all pointing at the same
rules:

| Tool | Entry point ctxinit generates | How that tool uses it |
| --- | --- | --- |
| **Claude Code** | `CLAUDE.md` | Auto-loaded every session; `@context/rules/*.md` imports pull the rules into context. |
| **Codex** (and other `AGENTS.md` readers) | `AGENTS.md` | Read at session start; references `context/rules/` by path. |
| **Cursor** | `.cursor/rules/context.mdc` | A thin stub (`alwaysApply: true`) whose only job is to point at `context/rules/` — Cursor needs a file to glob, so this exists to satisfy that, not to duplicate content. |

Running `ctxinit`/`ctxinit --sync` *as a slash command* is native to Claude Code (it's a Claude Code
Skill — see below). In Codex or Cursor you can still get the same result by pointing the assistant
at `SKILL.md` directly (see **Using it from Codex or Cursor** below) — once `context/` exists, all
three tools read the exact same rules going forward regardless of which one generated them.

## Usage

| Command | What it does |
| --- | --- |
| `/ctxinit` | Interviews you (admin panel? portal? landing? mobile app? API? — or a free-form description), picks the house architecture (Flutter app · NestJS API · Next.js web · PostgreSQL), and generates the full `context/` hub + `CLAUDE.md`/`AGENTS.md`/`.cursor` entry points. |
| `/ctxinit --sync` | Scans the codebase and regenerates `context/map.md` plus the component-reuse registry in rule 01; flags near-duplicate components as technical-debt entries. |

## Install

### Claude Code (native — recommended)

Clone and symlink into your skills directory:

```bash
git clone git@github.com:VexloCa/ctxinit.git
ln -s "$(pwd)/ctxinit" ~/.claude/skills/ctxinit
```

Claude Code auto-discovers skills under `~/.claude/skills/` from their `SKILL.md` frontmatter — no
further setup needed, `/ctxinit` and `/ctxinit --sync` become available immediately.

If you want guaranteed triggering on the exact slash command (rather than relying on
description-based auto-triggering), add an explicit pointer to `~/.claude/CLAUDE.md`:

```markdown
# ctxinit
- **ctxinit** (`~/.claude/skills/ctxinit/SKILL.md`) - initialize a project's context/ knowledge hub
  and engineering rules; `--sync` regenerates the map + component registry. Trigger: `/ctxinit`
When the user types `/ctxinit`, invoke the Skill tool with `skill: "ctxinit"` before doing anything else.
```

Only want it in one project, not globally? Symlink into the repo instead:

```bash
ln -s /path/to/ctxinit .claude/skills/ctxinit
```

### Codex

Codex doesn't have Claude Code's bundled-skill format, but it does read custom prompt files as
slash commands from `~/.codex/prompts/`. Point one at the skill:

```bash
git clone git@github.com:VexloCa/ctxinit.git ~/tools/ctxinit
mkdir -p ~/.codex/prompts
printf '%s\n' \
  "Read and follow ~/tools/ctxinit/SKILL.md exactly, including its references/ and templates/ files." \
  > ~/.codex/prompts/ctxinit.md
```

That makes `/ctxinit` available in Codex sessions. (Custom-prompt support varies by Codex CLI
version — if `/ctxinit` doesn't appear, use the universal fallback below instead.)

### Cursor

Some Cursor versions support custom commands under `.cursor/commands/`; if yours does:

```bash
git clone git@github.com:VexloCa/ctxinit.git ~/tools/ctxinit
mkdir -p .cursor/commands
printf '%s\n' \
  "Read and follow ~/tools/ctxinit/SKILL.md exactly, including its references/ and templates/ files." \
  > .cursor/commands/ctxinit.md
```

Otherwise, use the universal fallback.

### Universal fallback (any AI coding assistant)

Every one of these tools can read a file and follow it. Clone the repo anywhere and, in a chat
session, say:

> Read `ctxinit/SKILL.md` and follow it — I want to initialize the `context/` knowledge hub for
> this project.

That's the whole mechanism `/ctxinit` triggers under the hood; no plugin system required.

## After it runs

Once `context/` exists (from any of the tools above), it's tool-agnostic. Open the same repo in
Claude Code, Codex, or Cursor and each one reads its own entry point (`CLAUDE.md` / `AGENTS.md` /
`.cursor/rules/context.mdc`), which all resolve back to the identical rules in `context/rules/`.
Edit a rule once, every tool sees the change next session.

## Layout

```
ctxinit/
├── SKILL.md                  # the skill — modes, interview, generation steps, single-source law
├── references/
│   ├── interview.md          # question flow + description→surfaces mapping + placeholder map
│   ├── architectures.md      # house stacks per surface, repo layouts (monorepo/multi-repo)
│   └── sync.md               # --sync procedure (map + component registry + debt flagging)
└── templates/                # generic, placeholder-driven templates the skill instantiates
    ├── context-README.md     # the hub's "map of the map"
    ├── map.md                # where-is-it index skeleton
    ├── rules/00…06           # foundation · components · data/forms/state · docs · plans · security · testing
    ├── decisions/            # ADR README + template
    ├── debt/README.md        # technical-debt registry
    └── agents/               # CLAUDE.md / AGENTS.md / cursor-context.mdc pointer templates
```

## Design principles

- **Single source, zero copies** — `context/rules/` is the one canonical rule set; every agent
  entry point is a pointer. Any AI agent generating its own config for the repo is instructed to
  point, never paste.
- **Component-based + reuse before creation** — one implementation per capability; the `--sync`
  registry makes reuse discoverable.
- **Security as standing law** — OWASP ASVS L2 baseline: auth-first, server-side validation,
  tenancy scoping in the query, no fallback secrets, content-sniffed uploads, durable rate limits.
- **Debt is logged, never extended** — known shortcuts get a TD id, severity, and status.
- **Decisions get ADRs** — with alternatives and supersede chains, so nothing is silently
  re-litigated.

## License

MIT
