# `/ctxinit --sync` — map + component registry regeneration

Sync keeps two generated artifacts truthful without touching anything hand-written:

1. `context/map.md` — the *where-is-it* structural index of the repo
2. the **component-reuse registry** inside `context/rules/01-component-architecture.md`

Sync **never** rewrites rules text, docs, decisions, or plans. Its only write outside the two
artifacts is *appending* newly discovered debt to `debt/README.md`.

## 1. Scan

- Enumerate tracked files (`git ls-files`, else a tree walk honoring .gitignore). Skip
  `node_modules/`, build output, lockfiles, generated migration snapshots.
- Identify per app: routes/screens, API endpoints, data layer (schema/migrations), shared
  component directories, state stores, scripts, env example.
- For Flutter: `lib/` feature folders, shared widgets package, routes.
- For NestJS: modules, controllers (the API surface), providers, entities/schema.
- For Next.js: route groups/pages, `api/` handlers, `components/` layers.

## 2. Regenerate `context/map.md`

Structure (see `templates/map.md` for the skeleton):

- Header: purpose ("orient without re-scanning the tree"), the no-content-duplication warning
  (map points into `docs/`, it never re-explains features), regeneration hint, and
  `Last generated: YYYY-MM-DD`.
- **§ Top-level layout** — annotated tree, one line per top-level folder.
- **§ Per app**: routes/screens table · API surface table (grouped by domain) · data layer ·
  shared components by layer · scripts/tooling.
- Flag structural overlaps you notice ("two folders own the same concern") inline with a
  **see §debt** marker rather than prose judgments.

Full rewrite each time — the map is generated, not curated. Preserve nothing but the file path.

## 3. Regenerate the component registry

In `context/rules/01-component-architecture.md`, replace everything between:

```
<!-- component-registry:start -->
…
<!-- component-registry:end -->
```

with a table per layer (base / composite / domain-shared), columns:

| Component | Path | Purpose | Reuse how |
| --- | --- | --- | --- |

"Reuse how" is the one line that makes reuse real: the variant/prop surface ("`size` + `intent`
cva variants", "wrap, don't fork — accepts `renderFooter`"). A component nobody can figure out how
to reuse will be duplicated.

While building the table, actively look for **near-duplicates** (two components with the same
capability, copy-pasted styling blocks, a second `formatMoney`). Each confirmed one becomes a
`TD-NNN` row appended to `debt/README.md` (severity per its README) — that's the "technical debts
must be listed" law in action.

Also reconcile `context/docs/components/`: every shared component is supposed to have a doc file
(rule 01). List missing docs in the sync summary — create stubs only if the user says yes.

## 4. Report

End with: what changed in the map, component counts per layer, near-duplicates flagged (with the
new TD ids), and missing component docs.
