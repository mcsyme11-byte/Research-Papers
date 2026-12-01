#!/usr/bin/env python3
"""MS Papers / Research · wording check.

Everything in this repository is public. This looks through every text file for personal details that must never be
published (home paths, PC user names, phone numbers, school or age details, place names close to home) and for a
missing credit line. Run before pushing:  python3 dev/check_wording.py      (GitHub runs it on every push.)

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = {".md", ".json", ".bib", ".py", ".css", ".yml", ".yaml", ".txt", ".tmpl", ".html", ".cff"}
SKIP = {pathlib.Path("dev/check_wording.py"), pathlib.Path("dev/papers/fonts/OFL.txt"),
        pathlib.Path("dev/papers/csl/ieee.csl")}
RULES = [
    (r"[A-Za-z]:\\Users\\", "a Windows user folder"),
    (r"/Users/[A-Za-z]", "a Mac user folder"),
    (r"/home/(?!runner\b)[a-z]", "a Linux home folder"),
    (r"\bOneDrive\b", "a personal cloud folder"),
    (r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b", "a phone number"),
    (r"\b(\d{1,2}) years? old\b", "an age"),
    (r"\b(grade|gr\.)\s?\d{1,2}\b", "a school grade"),
    (r"\b(high school|junior high|middle school)\b", "a school"),
    (r"\b(Canmore|Bow Valley|Charles Carey)\b", "a place close to home"),
    (r"\bVATSIM\s*(ID|CID)\b|\bCID\s*\d{6,}", "a network ID"),
    (r"\b\d{1,5}\s+\w+\s+(Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Crescent|Cres|Way)\b\.?", "a street address"),
]
NEED_CREDIT = ["README.md", "CLAUDE.md", "LICENSE.md"]


def main():
    bad = []
    for f in sorted(ROOT.rglob("*")):
        rel = f.relative_to(ROOT)
        if not f.is_file() or rel.parts[0] in (".git", "_site", "_drafts") or rel in SKIP or f.suffix not in TEXT:
            continue
        for n, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for pat, what in RULES:
                if re.search(pat, line, re.I):
                    bad.append(f"{rel}:{n}: {what}: {line.strip()[:100]}")
    for name in NEED_CREDIT:
        f = ROOT / name
        if f.exists() and "Malcolm Syme" not in f.read_text(encoding="utf-8"):
            bad.append(f"{name}: the credit line (© 2026 Malcolm Syme · mcsyme11@gmail.com) is missing")
    for b in bad:
        print("✗", b)
    print(f"Wording check: {'nothing personal found' if not bad else f'{len(bad)} problem(s)'}.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
