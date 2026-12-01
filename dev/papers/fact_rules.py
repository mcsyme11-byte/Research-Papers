"""MS Papers / Research · the automatic fact-check gate.

A paper can't be published until every source it cites has been checked against the source itself, and every
number in its text is either cited or shown as the paper's own worked calculation. The checking is done by a reader
(a fresh check that didn't write the paper); this file makes sure it was done, recorded, and complete.

Each paper keeps the record in papers/<folder>/factcheck.json:

  {
    "revision": 2,                       the paper's revision this check covers (must match paper.json)
    "checked_by": "Independent check: a fresh chat that did not write the paper",
    "sources": {
      "<citation key>": {
        "checked": "YYYY-MM-DD",
        "where": "the page, section, table or web page where the claims were found",
        "supports": "what the paper uses this source for, in a few words",
        "result": "confirmed" | "corrected"      (corrected: the text was fixed to match the source)
      }
    },
    "calculations": [
      { "value": "9%", "how": "Equation 2 with e = 0.80 and 0.88", "checked": "YYYY-MM-DD" }
    ],
    "decisions": [                       claims Malcolm chose to keep although no source confirms them
      { "value": "4.4 m", "claim": "A350 winglet height", "how": "estimated from …",
        "marked": "called an unofficial estimate in the text", "decided": "YYYY-MM-DD" }
    ]
  }

build_papers.py runs it on every --check and every push. On status "review" its findings are listed as to-dos; on
"published" any finding stops publishing.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import datetime as dt
import json
import re

RESULTS = ("confirmed", "corrected")
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?:\s?%)?(?![\w])")
# Not claims: references to the paper's own parts, chemical subscripts, and names that contain numbers
NOT_CLAIMS = [
    r"~[^~\s]+~", r"\^[^^\s]+\^",                                            # CO~2~, m^2^
    r"\b(?:[Ss]ections?|[Cc]hapters?|[Ff]igures?|[Ff]igs?\.|[Tt]ables?|[Ee]quations?|[Ee]qs?\.|[Aa]ppendix|[Pp]arts?|"
    r"[Ss]teps?|[Rr]ules?|[Rr]evision|MSP-)\s*\d+(?:\.\d+)*(?:\s*(?:,|and|to|–|-)\s*\d+(?:\.\d+)*)*",
    r"\b[A-Za-z]+[-‑]?\d[\w.-]*\b",                                         # A320, B737-800, F-35, CO2, NACA0012
    r"\b(?:Boeing|Airbus|NACA|Falcon|Embraer|Bombardier|Dash|ATR|Cessna|Alpha|Apollo|Saturn|Ariane|Antares|Atlas|"
    r"Delta|Titan|Soyuz|Gemini|Mercury|Concorde|Lockheed|Douglas|DC|MD|CRJ|Model|Flight|Runway|Gate|Terminal)"
    r"\s+[A-Z]?\d[\w-]*",                                                   # Boeing 737, NACA 2412, Runway 17L
    r"\b(?:I{1,3}|IV|V|VI{0,3}|IX|X)\b",                                     # Alpha I, Saturn V
    r"\b7[0-8]7(?:-\w+|['’]s)?\b",                                          # 737, 777-9, 787's
]


def _date(s):
    try:
        d = dt.date.fromisoformat(str(s))
        return d <= dt.date.today() + dt.timedelta(days=1)
    except ValueError:
        return False


def sentences_with_numbers(md):
    """Sentences of running text that contain a number and have no source: not cited themselves, and not straight
    after a cited sentence in the same paragraph (which they continue). Skips code, equations, headings, tables,
    figures, captions, citation brackets, references to the paper's own sections, and names with numbers in them."""
    t = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    keep = []
    for line in t.splitlines():
        s = line.strip()
        if (not s or s.startswith(("#", "|", "!", "Table:", ":::")) or re.match(r"^\|?[-:| ]+\|?$", s)):
            keep.append("")
            continue
        keep.append(re.sub(r"^\s*([-*+]|\d+\.)\s+", "", line))
    t = "\n".join(keep)
    t = re.sub(r"`[^`]*`", " ", t)
    t = re.sub(r"\$[^$\n]*\$", " ", t)
    out = []
    for para in re.split(r"\n\s*\n", t):
        para = " ".join(para.split())
        prev_cited = False
        for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", para):
            cited_here = "@" in sent
            bare = re.sub(r"\[[^\]]*@[^\]]*\]", " ", sent)
            for pat in NOT_CLAIMS:
                bare = re.sub(pat, " ", bare)
            if NUM.search(bare) and not cited_here and not prev_cited:
                out.append((sent, [n.strip() for n in NUM.findall(bare)]))
            prev_cited = cited_here
    return out


def check(paper_dir, md, meta, cited):
    """Problems with the fact-check record. Returns a list of strings."""
    p = []
    f = paper_dir / "factcheck.json"
    if not f.is_file():
        return ["fact check: factcheck.json is missing (copy it from papers/_template/ and check every source)"]
    try:
        fc = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"fact check: factcheck.json isn't valid JSON: {e}"]

    if fc.get("revision") != meta.get("revision"):
        p.append(f"fact check: it covers revision {fc.get('revision')}, but the paper is revision "
                 f"{meta.get('revision')}; check the new revision")
    if not str(fc.get("checked_by", "")).strip():
        p.append('fact check: say who checked it in "checked_by" (a fresh check that didn\'t write the paper)')

    srcs = fc.get("sources", {}) or {}
    for k in sorted(cited):
        e = srcs.get(k)
        if not isinstance(e, dict):
            p.append(f"fact check: source @{k} hasn't been checked")
            continue
        if e.get("result") not in RESULTS:
            p.append(f'fact check: @{k}: "result" must be confirmed or corrected (a claim that can\'t be '
                     f"confirmed comes out of the paper)")
        if not _date(e.get("checked")):
            p.append(f'fact check: @{k}: "checked" must be the date it was checked (YYYY-MM-DD)')
        for field in ("where", "supports"):
            if not str(e.get(field, "")).strip():
                p.append(f'fact check: @{k}: "{field}" is empty')
    for k in sorted(set(srcs) - set(cited)):
        p.append(f"fact check: @{k} is in factcheck.json but no longer cited; remove it")

    calcs = fc.get("calculations", []) or []
    known = set()
    for c in calcs:
        if not (isinstance(c, dict) and str(c.get("value", "")).strip() and str(c.get("how", "")).strip()
                and _date(c.get("checked"))):
            p.append('fact check: each calculation needs "value", "how" and "checked" (YYYY-MM-DD)')
            continue
        known.add(str(c["value"]).strip())
    for d in fc.get("decisions", []) or []:
        if not (isinstance(d, dict) and all(str(d.get(k, "")).strip() for k in ("value", "claim", "how", "marked"))
                and _date(d.get("decided"))):
            p.append('fact check: each decision needs "value", "claim", "how", "marked" and "decided" (YYYY-MM-DD)')
            continue
        if str(d["value"]).strip() not in md:
            p.append(f'fact check: decision "{d["claim"]}": its value {d["value"]} isn\'t in the paper any more')
        known.add(str(d["value"]).strip())
    for sent, nums in sentences_with_numbers(md):   # already skips sentences cited, or right after a cited one
        flat = sent.replace("\u2009", " ").replace("\u00a0", " ")
        if any(v in flat or v.replace(" ", "") in flat.replace(" ", "") for v in known):
            continue                                   # the paper's own worked number, recorded and checked
        p.append("fact check: a number with no source: “" + (sent[:110] + ("…" if len(sent) > 110 else ""))
                 + "” (cite it, or record it in factcheck.json \"calculations\")")
    return p
