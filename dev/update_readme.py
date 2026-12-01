#!/usr/bin/env python3
"""MS Papers / Research · keeps the README's Papers table true.

The table between <!-- papers:start --> and <!-- papers:end --> in README.md is written from the papers themselves
(each papers/<folder>/paper.json) and from docs/planned-papers.json, so it can't drift from the repository.

    python3 dev/update_readme.py           rewrite the table (run it after changing any paper.json)
    python3 dev/update_readme.py --check   say whether it's up to date (build_papers.py --check runs this)

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- papers:start -->", "<!-- papers:end -->"
STATUS = {"outline": "Outline", "draft": "Drafting", "review": "In review", "published": "Finished"}
NBH = "\u2011"   # non-breaking hyphen, so MSP-001 never splits across two lines


def cell(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def rows():
    out = []
    for d in sorted((ROOT / "papers").iterdir()):
        if not d.is_dir() or d.name.startswith("_") or not (d / "paper.json").is_file():
            continue
        try:
            m = json.loads((d / "paper.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        status = STATUS.get(m.get("status"), cell(m.get("status")))
        if m.get("status") == "published":
            status = (f"Published · rev. {m.get('revision')}" if m.get("show") is True and m.get("cleared")
                      else "Finished, awaiting clearance")
        topic = m.get("subtitle") or m.get("summary") or ""
        out.append((str(m.get("number", "")), f"| {cell(m.get('number')).replace('-', NBH)} | **{cell(m.get('title'))}** | "
                    f"{cell(topic)} | {status} |"))
    out.sort()
    lines = [r for _, r in out]
    try:
        planned = json.loads((ROOT / "docs" / "planned-papers.json").read_text(encoding="utf-8")).get("planned", [])
    except FileNotFoundError:
        planned = []
    made = {d.name for d in (ROOT / "papers").iterdir() if d.is_dir()}
    for p in planned:
        if p.get("folder") in made:
            continue
        series = f" ({cell(p['series'])})" if p.get("series") else ""
        lines.append(f"| — | **{cell(p.get('title'))}**{series} | {cell(p.get('topic'))} | Planned |")
    if not lines:
        lines.append("| — | The first paper is on its way | | |")
    return "\n".join(["| No. | Paper | Topic | Status |", "|---|---|---|---|", *lines])


def render(text):
    a, b = text.index(START), text.index(END)
    return text[:a + len(START)] + "\n" + rows() + "\n" + text[b:]


def main():
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit(f"STOP: README.md has lost its {START} / {END} markers")
    new = render(text)
    if "--check" in sys.argv:
        if new != text:
            print("✗ README.md's Papers table is out of date: run  python3 dev/update_readme.py")
            sys.exit(1)
        print("README.md's Papers table is up to date.")
        return
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md's Papers table rewritten.")
    else:
        print("README.md's Papers table was already up to date.")


if __name__ == "__main__":
    main()
