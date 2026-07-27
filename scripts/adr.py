#!/usr/bin/env python3
"""adr.py — a tiny, dependency-free CLI for an Architecture Decision Record log.

Subcommands:
  locate                 Print the detected log directory (exit 3 if none found).
  init                   Scaffold a log: directory + index README + template.
  new "<title>"          Create the next ADR; optionally supersede an older one.
  status <id> <status>   Change an ADR's status in place.
  index                  Regenerate the index table and supersede chains in README.
  list                   Print the ADRs (optionally filtered by --status).

Everything uses only the Python standard library (3.8+). No YAML dependency: a
minimal frontmatter parser handles the flat schema this skill defines.
"""
from __future__ import annotations

import argparse
import datetime
import os
import re
import sys

VALID_STATUSES = ["Proposed", "Accepted", "Rejected", "Superseded", "Deprecated"]
FRONTMATTER_ORDER = [
    "id", "title", "status", "date", "deciders",
    "tags", "supersedes", "superseded_by", "related",
]
LIST_KEYS = {"tags", "supersedes", "superseded_by", "related"}
AUTODETECT_DIRS = [
    "context/decisions", "docs/decisions", "docs/adr", "doc/adr", "docs/architecture/decisions",
    "adr", "decisions",
]
INDEX_START, INDEX_END = "<!-- ADR-INDEX:START -->", "<!-- ADR-INDEX:END -->"
CHAINS_START, CHAINS_END = "<!-- ADR-CHAINS:START -->", "<!-- ADR-CHAINS:END -->"

# ctxinit keeps exactly one ADR template — templates/decisions/template.md — shared between the
# `init` scaffolder and this CLI, instead of a second copy under assets/.
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_PATH = os.path.join(SKILL_DIR, "templates", "decisions", "template.md")


# --------------------------------------------------------------------------- IO

def _today() -> str:
    return datetime.date.today().isoformat()


def slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return re.sub(r"-{2,}", "-", s) or "decision"


def parse_frontmatter(text: str):
    """Return (meta: dict, body: str). meta values are str or list[str]."""
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    if lines[0].strip() != "---":
        return {}, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    meta = {}
    for line in lines[1:end]:
        if not line.strip() or ":" not in line:
            continue
        key, _, raw = line.partition(":")
        key, raw = key.strip(), raw.strip()
        if raw.startswith("[") and raw.endswith("]"):
            inner = raw[1:-1].strip()
            meta[key] = [x.strip().strip("'\"") for x in inner.split(",") if x.strip()]
        else:
            meta[key] = raw.strip("'\"")
    body = "\n".join(lines[end + 1:])
    return meta, body


def dump_frontmatter(meta: dict) -> str:
    keys = FRONTMATTER_ORDER + [k for k in meta if k not in FRONTMATTER_ORDER]
    out = ["---"]
    for k in keys:
        if k not in meta:
            continue
        v = meta[k]
        if isinstance(v, list) or k in LIST_KEYS:
            items = v if isinstance(v, list) else ([v] if v else [])
            out.append(f"{k}: [{', '.join(str(x) for x in items)}]")
        else:
            out.append(f"{k}: {v}")
    out.append("---")
    return "\n".join(out)


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


# ------------------------------------------------------------------------- log

def locate_dir(explicit: str | None) -> str | None:
    if explicit:
        return explicit if os.path.isdir(explicit) else None
    for d in AUTODETECT_DIRS:
        if os.path.isdir(d) and any(re.match(r"\d{4}-", f) for f in os.listdir(d)):
            return d
    for d in AUTODETECT_DIRS:
        if os.path.isdir(d):
            return d
    return None


def adr_files(d: str):
    if not os.path.isdir(d):
        return []
    files = [f for f in os.listdir(d) if re.match(r"\d{4}-.*\.md$", f)]
    return sorted(files)


def load_all(d: str):
    """Return list of dicts: {file, meta, body} sorted by id."""
    records = []
    for f in adr_files(d):
        meta, body = parse_frontmatter(read(os.path.join(d, f)))
        meta.setdefault("id", f[:4])
        records.append({"file": f, "meta": meta, "body": body})
    records.sort(key=lambda r: r["meta"].get("id", "9999"))
    return records


def next_id(d: str) -> str:
    ids = [int(r["meta"]["id"]) for r in load_all(d) if str(r["meta"].get("id", "")).isdigit()]
    return f"{(max(ids) + 1) if ids else 1:04d}"


def find_by_id(d: str, adr_id: str):
    adr_id = f"{int(adr_id):04d}"
    for r in load_all(d):
        if f"{int(r['meta']['id']):04d}" == adr_id:
            return r
    return None


# --------------------------------------------------------------------- commands

def cmd_locate(args):
    d = locate_dir(args.dir)
    if not d:
        print("No ADR log found. Run: adr.py init --dir context/decisions", file=sys.stderr)
        return 3
    print(d)
    return 0


def _index_scaffold() -> str:
    legend = (
        "| Status | Meaning |\n| --- | --- |\n"
        "| **Proposed** | Drafted, not yet ratified. Not binding. |\n"
        "| **Accepted** | In force — this is how we do it. |\n"
        "| **Rejected** | Considered and decided against. |\n"
        "| **Superseded** | Overturned by a later ADR (see `superseded_by`). |\n"
        "| **Deprecated** | No longer relevant; not directly replaced. |\n"
    )
    return (
        "# Decision Log (ADRs)\n\n"
        "Durable record of the significant decisions in this project — what was decided, why, the\n"
        "alternatives, and which decisions supersede which. One decision per file (`NNNN-slug.md`).\n"
        "To change a decision, add a *new* ADR that supersedes the old one; never rewrite history.\n\n"
        "The tables below are generated — run `adr.py index` after edits; do not hand-edit between the\n"
        "markers.\n\n"
        "## Status legend\n\n" + legend + "\n"
        "## Index\n\n"
        f"{INDEX_START}\n{INDEX_END}\n\n"
        "## Supersede chains\n\n"
        f"{CHAINS_START}\n{CHAINS_END}\n"
    )


def cmd_init(args):
    d = args.dir or "context/decisions"
    os.makedirs(d, exist_ok=True)
    readme = os.path.join(d, "README.md")
    if not os.path.exists(readme):
        write(readme, _index_scaffold())
    tmpl_dst = os.path.join(d, "template.md")
    if not os.path.exists(tmpl_dst) and os.path.exists(TEMPLATE_PATH):
        write(tmpl_dst, read(TEMPLATE_PATH))
    _render_index(d)
    print(f"Initialized ADR log at {d}")
    return 0


def cmd_new(args):
    d = args.dir or locate_dir(None) or "context/decisions"
    os.makedirs(d, exist_ok=True)
    if not os.path.exists(os.path.join(d, "README.md")):
        write(os.path.join(d, "README.md"), _index_scaffold())

    nid = next_id(d)
    slug = slugify(args.title)
    fname = f"{nid}-{slug}.md"
    tmpl = read(TEMPLATE_PATH) if os.path.exists(TEMPLATE_PATH) else _fallback_template()

    supersedes = [f"{int(x):04d}" for x in (args.supersedes or [])]
    meta = {
        "id": nid,
        "title": args.title,
        "status": args.status,
        "date": _today(),
        "deciders": args.deciders or "TODO",
        "tags": [t.strip() for t in (args.tags.split(",") if args.tags else []) if t.strip()],
        "supersedes": supersedes,
        "superseded_by": [],
        "related": [],
    }
    _, body = parse_frontmatter(tmpl)
    if not body.strip():
        body = _fallback_body()
    body = body.replace("NNNN", nid).replace("<title>", args.title)
    content = dump_frontmatter(meta) + "\n\n# " + nid + " — " + args.title + "\n" + _strip_leading_h1(body)
    write(os.path.join(d, fname), content)

    # Wire supersede: flip the superseded ADRs.
    for old in supersedes:
        rec = find_by_id(d, old)
        if not rec:
            print(f"warning: --supersedes {old} not found", file=sys.stderr)
            continue
        rec["meta"]["status"] = "Superseded"
        sb = rec["meta"].get("superseded_by") or []
        if nid not in sb:
            sb.append(nid)
        rec["meta"]["superseded_by"] = sb
        write(os.path.join(d, rec["file"]),
              dump_frontmatter(rec["meta"]) + "\n" + rec["body"])

    _render_index(d)
    print(os.path.join(d, fname))
    return 0


def cmd_status(args):
    d = args.dir or locate_dir(None)
    if not d:
        print("No ADR log found.", file=sys.stderr)
        return 3
    if args.status not in VALID_STATUSES:
        print(f"Invalid status. Choose one of: {', '.join(VALID_STATUSES)}", file=sys.stderr)
        return 2
    rec = find_by_id(d, args.id)
    if not rec:
        print(f"ADR {args.id} not found in {d}", file=sys.stderr)
        return 4
    rec["meta"]["status"] = args.status
    write(os.path.join(d, rec["file"]),
          dump_frontmatter(rec["meta"]) + "\n" + rec["body"])
    _render_index(d)
    print(f"{rec['file']} -> {args.status}")
    return 0


def cmd_list(args):
    d = args.dir or locate_dir(None)
    if not d:
        print("No ADR log found.", file=sys.stderr)
        return 3
    for r in load_all(d):
        m = r["meta"]
        if args.status and m.get("status") != args.status:
            continue
        tags = ", ".join(m.get("tags") or [])
        print(f"{m.get('id')}  {m.get('status',''):11}  {m.get('title','')}   [{tags}]")
    return 0


def cmd_index(args):
    d = args.dir or locate_dir(None)
    if not d:
        print("No ADR log found.", file=sys.stderr)
        return 3
    _render_index(d)
    print(f"Regenerated index in {os.path.join(d, 'README.md')}")
    return 0


# ------------------------------------------------------------------ index build

def _render_index(d: str) -> None:
    readme = os.path.join(d, "README.md")
    text = read(readme) if os.path.exists(readme) else _index_scaffold()

    rows = ["| ID | Decision | Status | Tags |", "| --- | --- | --- | --- |"]
    chains = []
    for r in load_all(d):
        m = r["meta"]
        status = m.get("status", "")
        disp_status = f"**{status}**" if status in ("Proposed", "Superseded", "Deprecated", "Rejected") else status
        tags = ", ".join(m.get("tags") or [])
        title = m.get("title", "").replace("|", "\\|")
        rows.append(f"| [{m['id']}](./{r['file']}) | {title} | {disp_status} | {tags} |")
        for old in (m.get("supersedes") or []):
            chains.append(f"- `{m['id']}` supersedes `{int(old):04d}` — {title}")

    table = "\n".join(rows)
    next_line = f"\n\n_Next free ID: **{next_id(d)}**._"
    chain_block = "\n".join(chains) if chains else "_None yet._"

    text = _replace_between(text, INDEX_START, INDEX_END, table + next_line)
    text = _replace_between(text, CHAINS_START, CHAINS_END, chain_block)
    write(readme, text)


def _replace_between(text: str, start: str, end: str, payload: str) -> str:
    block = f"{start}\n{payload}\n{end}"
    if start in text and end in text:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, text, flags=re.S)
    return text.rstrip() + "\n\n" + block + "\n"


def _strip_leading_h1(body: str) -> str:
    lines = body.splitlines()
    out, dropped = [], False
    for ln in lines:
        if not dropped and ln.startswith("# "):
            dropped = True
            continue
        out.append(ln)
    return "\n".join(out).lstrip("\n")


def _fallback_template() -> str:
    return "---\n---\n\n# NNNN — <title>\n" + _fallback_body()


def _fallback_body() -> str:
    return (
        "\n## Context\n\nWhat forced a decision here?\n\n"
        "## Decision\n\nWhat we chose, stated actively.\n\n"
        "## Alternatives considered\n\n- **B** — why it lost.\n\n"
        "## Consequences\n\nWhat this makes easy/hard and what it commits us to.\n\n"
        "## Links\n\n- \n"
    )


# ------------------------------------------------------------------------- main

def main(argv=None):
    p = argparse.ArgumentParser(prog="adr", description="Architecture Decision Record CLI")
    # Shared --dir so it works both before and after the subcommand.
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--dir", help="path to the ADR log directory")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("locate", parents=[common])
    sub.add_parser("init", parents=[common])
    sub.add_parser("index", parents=[common])

    pn = sub.add_parser("new", parents=[common])
    pn.add_argument("title")
    pn.add_argument("--status", default="Accepted", choices=VALID_STATUSES)
    pn.add_argument("--tags", default="")
    pn.add_argument("--deciders", default="")
    pn.add_argument("--supersedes", action="append", help="id of an ADR this one overturns (repeatable)")

    ps = sub.add_parser("status", parents=[common])
    ps.add_argument("id")
    ps.add_argument("status")

    pl = sub.add_parser("list", parents=[common])
    pl.add_argument("--status", default="")

    args = p.parse_args(argv)
    handlers = {
        "locate": cmd_locate, "init": cmd_init, "new": cmd_new,
        "status": cmd_status, "list": cmd_list, "index": cmd_index,
    }
    return handlers[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
