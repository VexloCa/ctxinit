# FAQ & rationale

### What is an ADR, really?

A short, dated record of one significant decision: the situation that forced it, what was chosen, what was
rejected and why, and the consequences. The format traces back to Michael Nygard's 2011 write-up; this
skill uses a lightweight variant with explicit supersede links.

### When should I record one?

When a choice is **significant and not obvious from the code**: architecture and data-model choices, API
contracts, security/auth models, build-vs-buy, framework/library selection, or a deliberate *rejection*.
Skip the trivial and the self-evident — an ADR for "we use 2-space indent" is noise.

### Rule of thumb

If a teammate might later ask *"why is it like this?"* or *"didn't we decide the opposite once?"*, it's an
ADR. If the answer is obvious from reading the code, it isn't.

### How is this different from docs, issues, or commit messages?

- **Docs** describe *how the system works now*. ADRs describe *why it works that way*.
- **Issues/PRs** are transient and scatter; ADRs are a durable, indexed log in the repo.
- **Commit messages** explain one change; ADRs explain a standing decision that outlives any single commit.

### Why keep superseded and rejected records instead of deleting them?

Because the *reasoning* is the value. A superseded ADR explains why the old choice was right at the time,
which is exactly what you need to judge whether the new one is actually better. A rejected ADR stops the
same idea from being re-proposed every quarter without new evidence.

### Won't the index drift from the files?

No — that's the point of the CLI. The index table, supersede chains, and "next id" are **generated** from
the ADR files (`adr.py index`), never hand-maintained. The `new`, `status`, and supersede commands
regenerate them automatically.

### Does this lock me into a directory or language?

No. The log directory is auto-detected (`docs/decisions/`, `docs/adr/`, `context/decisions/`, …) or set with
`--dir`. ADR files are plain Markdown; the CLI is standard-library Python. Nothing is framework-specific.

### Who ratifies a decision?

Whatever your team already uses. Record it as `Proposed` until then, and flip to `Accepted` with
`adr.py status <id> Accepted` once it's signed off. Only `Accepted` ADRs are binding.
