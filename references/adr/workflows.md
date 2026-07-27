# Workflows in depth

Detailed steps for each mode. The CLI (`scripts/adr.py`) is preferred everywhere; a manual fallback follows
each. All commands accept `--dir <path>`; without it the CLI auto-detects the log.

## Record a decision

1. **Gather substance** from the conversation, the diff, and the code: Context, Decision, Alternatives (with
   why each lost), Consequences. Ask at most 2–3 questions only for what is genuinely missing — most often
   the rejected alternatives.
2. **Create it:**
   ```
   python3 scripts/adr.py new "Adopt X for Y" --status Accepted --tags data,architecture --deciders "team"
   ```
   Assigns the next id, slugifies the title, stamps today, writes from the template, regenerates the index,
   and prints the path.
3. **Fill the body** in the created file — every section, tight prose.
4. **Conflict scan** before finishing (below).
5. **Report** the path, id, status, and any supersede recorded.

Manual: `next id = max(existing) + 1`; copy `templates/decisions/template.md` to `NNNN-slug.md`; fill
it; add the index row (or run `adr.py index`).

## Query the log

1. `python3 scripts/adr.py list [--status Accepted]` or open the index `README.md`.
2. Pick the relevant ADR(s) by title/tags; read them fully.
3. Answer with **decision + rationale (why alternatives lost) + status + supersede chain**. Follow
   `superseded_by` to the current ADR before answering "what do we do now".
4. If nothing matches, say so — don't invent. Offer commit history or a new ADR.

Follow a chain to the current decision:
```
python3 scripts/adr.py list | grep -i "<topic>"      # find the id
# open that file; if status is Superseded, open the id in its superseded_by
```

## Supersede an old decision

Use this whenever a new decision overturns an existing one — this is the feature that keeps the log
honest.

```
python3 scripts/adr.py new "Replace Y with Z" --supersedes 0007 --status Accepted
```

The CLI, atomically:
- creates the new ADR with `supersedes: [0007]`,
- sets `0007` to `status: Superseded` and `superseded_by: [<newid>]`,
- adds the chain line and regenerates the index.

Manual: create the new ADR with `supersedes: [0007]`; edit `0007` to `status: Superseded` +
`superseded_by: [<newid>]`; run `adr.py index` (or add the chain line by hand).

## Conflict detection (run during every record)

Before finishing a new ADR, check whether it collides with an existing one:
- **Overturns a prior decision** → run the supersede flow above.
- **Merely relates** → link it under Links with `[[NNNN-slug]]`.
- **Contradicts a still-`Accepted` ADR, but the user did not intend to replace it** → STOP. Quote the prior
  ADR and ask whether this supersedes it or the two need reconciling. Never leave two live `Accepted` ADRs
  disagreeing.

## Change a status in place

```
python3 scripts/adr.py status 0012 Accepted     # Proposed -> Accepted after sign-off
python3 scripts/adr.py status 0009 Deprecated   # the thing it governed was removed
```

## Set up a new log

```
python3 scripts/adr.py init --dir docs/decisions
```
Creates the directory, the index `README.md` (with markers + legend), and drops in `template.md`. Then
confirm the location and offer to record the first decision.
