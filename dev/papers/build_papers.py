#!/usr/bin/env python3
"""MS Papers / Research · paper builder.

Checks every paper in papers/, builds each one's PDF, draws a picture of every page, and writes the list the
portfolio's Studies page reads (papers/index.json). GitHub runs it after every push (.github/workflows/publish.yml);
chats run it with --check before pushing, and with --preview to look at a draft.

    python3 dev/papers/build_papers.py --check                 check every paper, build nothing
    python3 dev/papers/build_papers.py --preview <slug> [out]  build one paper's PDF and pages, draft or not
    python3 dev/papers/build_papers.py --out _site [--drafts _drafts]
                                                               the full build GitHub publishes

A paper reaches the published list only when its paper.json says "status": "published" and "show": true, and
"cleared" holds the date Malcolm reviewed it and said "cleared to publish" (never set by anyone else). Drafts
are built into --drafts (GitHub keeps them as a download on the run) and marked DRAFT on every page.
Folders starting with "_" (the template) are checked and built as drafts, never published.

Needs: pandoc 3 (pip: pypandoc_binary), weasyprint, matplotlib, pillow, and pdftoppm (poppler-utils).

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import argparse
import datetime as dt
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PAPERS = ROOT / "papers"
sys.path.insert(0, str(HERE))
import mathsvg  # noqa: E402
import format_rules  # noqa: E402
import fact_rules  # noqa: E402

CREDIT = "© {year} Malcolm Syme · mcsyme11@gmail.com"
AUTHOR = "Malcolm Syme"
SITE = "https://mcsyme11-byte.github.io/Research-Papers/"
STATUSES = ("outline", "draft", "review", "published")
SLUG = re.compile(r"^_?[a-z0-9]+(-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NUMBER = re.compile(r"^MSP-\d{3}$")
PAGE_DPI = 110          # Letter at 110 dpi = 935 x 1210 px, the size of the winglets paper's page pictures
FORMAT_VERSION = 1      # of index.json; a change to its fields goes to the portfolio chat as a hand-off
LIMITS = {"title": 120, "subtitle": 160, "summary": 200, "keywords": 8, "abstract_min": 80, "abstract_max": 300,
          "refs_min": 5}


# ---------------------------------------------------------------------------------------------------------- reading

def pandoc():
    try:
        import pypandoc
        return pypandoc.get_pandoc_path()
    except Exception:
        p = shutil.which("pandoc")
        if not p:
            sys.exit("STOP: pandoc isn't installed (pip install pypandoc_binary)")
        return p


def words(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", s))


def bib_keys(text):
    return re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", text)


def bib_entries(text):
    """{key: lowercase field names} for every entry, enough to check each entry is complete."""
    out = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", text, re.S):
        out[m.group(2)] = (m.group(1).lower(), {f.lower() for f in re.findall(r"^\s*(\w+)\s*=", m.group(3), re.M)})
    return out


def strip_code(md):
    md = re.sub(r"```.*?```", "", md, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", md)


def cites(md):
    """Every citation key used in the text: [@key], [@a; @b, p. 4], @key."""
    md = strip_code(md)
    md = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "", md)            # e-mail addresses aren't citations
    return set(re.findall(r"(?<![\w@])@([A-Za-z0-9_][\w:.#$%&+?<>~/-]*[A-Za-z0-9_])", md))


def images(md):
    """(caption, path) for every image in the text."""
    return re.findall(r"!\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)", strip_code(md))


class Paper:
    def __init__(self, folder):
        self.dir = folder
        self.slug = folder.name
        self.template = self.slug.startswith("_")
        self.meta, self.md, self.bib = {}, "", ""
        self.problems = []
        self.todos = []          # listed, not blocking (e.g. the fact check while a paper is in review)

    def load(self):
        p = self.problems
        if not SLUG.match(self.slug):
            p.append("folder name must be lowercase words joined by hyphens (e.g. greener-aviation)")
        try:
            self.meta = json.loads((self.dir / "paper.json").read_text(encoding="utf-8"))
        except FileNotFoundError:
            p.append("paper.json is missing (copy papers/_template/)")
            return self
        except json.JSONDecodeError as e:
            p.append(f"paper.json isn't valid JSON: {e}")
            return self
        if (self.dir / "paper.md").exists():
            self.md = (self.dir / "paper.md").read_text(encoding="utf-8")
        if (self.dir / "references.bib").exists():
            self.bib = (self.dir / "references.bib").read_text(encoding="utf-8")
        return self

    @property
    def status(self):
        return self.meta.get("status")

    @property
    def public(self):
        return not self.template and self.status == "published" and self.meta.get("show") is True

    @property
    def buildable(self):
        return self.status in ("draft", "review", "published")

    def check(self):
        p, m = self.problems, self.meta
        if not m:
            return self
        known = {"number", "title", "short", "subtitle", "date", "revision", "status", "show", "cleared", "summary",
                 "abstract", "keywords", "related"}
        for k in m:
            if k not in known:
                p.append(f'paper.json: unknown field "{k}" (allowed: {", ".join(sorted(known))})')
        for k in ("number", "title", "date", "revision", "status", "show"):
            if k not in m:
                p.append(f'paper.json: "{k}" is missing')
        if "number" in m and not NUMBER.match(str(m["number"])):
            p.append('paper.json: "number" is the series number, MSP- and three digits (e.g. MSP-001)')
        if not isinstance(m.get("title", ""), str) or not m.get("title", "").strip():
            p.append('paper.json: "title" must be text')
        elif len(m["title"]) > LIMITS["title"]:
            p.append(f'paper.json: "title" is over {LIMITS["title"]} characters')
        if len(m.get("subtitle", "") or "") > LIMITS["subtitle"]:
            p.append(f'paper.json: "subtitle" is over {LIMITS["subtitle"]} characters')
        if len(m.get("summary", "") or "") > LIMITS["summary"]:
            p.append(f'paper.json: "summary" is over {LIMITS["summary"]} characters')
        if "date" in m:
            try:
                assert DATE.match(str(m["date"]))
                dt.date.fromisoformat(m["date"])
            except Exception:
                p.append('paper.json: "date" must be a real date written YYYY-MM-DD')
        if "revision" in m and (not isinstance(m["revision"], int) or isinstance(m["revision"], bool)
                                or m["revision"] < 1):
            p.append('paper.json: "revision" must be a whole number, 1 or more')
        if m.get("status") not in STATUSES:
            p.append(f'paper.json: "status" must be one of {", ".join(STATUSES)}')
        if not isinstance(m.get("show"), bool):
            p.append('paper.json: "show" must be true or false')
        if m.get("show") is True and m.get("status") != "published":
            p.append('paper.json: "show" can only be true once "status" is "published"')
        # Malcolm's rule (Dec 1, 2026): nothing is published until he has reviewed the paper and said "cleared to
        # publish". The date he said it goes in "cleared"; without it, "show" can't be true.
        if m.get("show") is True:
            c = m.get("cleared")
            try:
                assert isinstance(c, str) and DATE.match(c)
                dt.date.fromisoformat(c)
                if "date" in m and DATE.match(str(m["date"])) and c < m["date"]:
                    p.append('paper.json: "cleared" is older than "date": this revision hasn\'t been cleared yet')
            except Exception:
                p.append('paper.json: "show" can only be true once Malcolm has reviewed the paper and said '
                         '"cleared to publish"; put that date in "cleared" (YYYY-MM-DD)')
        if self.template and m.get("show") is True:
            p.append('the template is never shown: set "show" to false')
        kw = m.get("keywords", [])
        if not isinstance(kw, list) or not all(isinstance(k, str) and k.strip() for k in kw):
            p.append('paper.json: "keywords" must be a list of words')
        elif len(kw) > LIMITS["keywords"]:
            p.append(f'paper.json: no more than {LIMITS["keywords"]} keywords')
        for r in m.get("related", []) or []:
            if not (isinstance(r, dict) and r.get("label") and str(r.get("url", "")).startswith("https://")):
                p.append('paper.json: each "related" entry needs a "label" and an https:// "url"')

        if not self.buildable:
            return self                     # an outline has no text to check yet

        if not self.md.strip():
            p.append("paper.md is empty")
        if re.search(r"^#\s", self.md, re.M) is None:
            p.append("paper.md has no sections (start each with '# Heading')")
        if re.search(r"^#\s+(References|Bibliography)\s*$", self.md, re.M | re.I):
            p.append("paper.md: leave out the References heading; the list is added automatically")
        for name, why in (("abstract", "the abstract goes in paper.json"),):
            if re.search(rf"^#\s+{name}\s*$", self.md, re.M | re.I):
                p.append(f"paper.md: no '# Abstract' section; {why}")

        p.extend(format_rules.markdown(self.md, self.status == "published" and not self.template))

        keys = bib_keys(self.bib)
        dupes = {k for k in keys if keys.count(k) > 1}
        for k in sorted(dupes):
            p.append(f"references.bib: {k} appears twice")
        used = cites(self.md)
        for k in sorted(used - set(keys)):
            p.append(f"paper.md cites @{k}, which isn't in references.bib")
        entries = bib_entries(self.bib)
        for k, (kind, fields) in sorted(entries.items()):
            if "title" not in fields:
                p.append(f"references.bib: {k} has no title")
            if not ({"author", "editor", "organization", "institution", "publisher"} & fields):
                p.append(f"references.bib: {k} needs an author, editor, organization, institution or publisher")
            if not ({"year", "date"} & fields):
                p.append(f"references.bib: {k} has no year")
            if kind in ("online", "misc", "techreport", "report") and not ({"url", "doi"} & fields):
                p.append(f"references.bib: {k} is a {kind} and needs a url or doi so it can be checked")

        for cap, src in images(self.md):
            if re.match(r"^[a-z]+://", src):
                p.append(f"paper.md: figure {src} must be a file in figures/, not a web address")
                continue
            if not (self.dir / src).resolve().is_relative_to(self.dir.resolve()):
                p.append(f"paper.md: figure {src} must be inside the paper's folder")
            elif not (self.dir / src).is_file():
                p.append(f"paper.md: figure {src} doesn't exist")
            if not re.search(r"\bSource:", cap):
                p.append(f"paper.md: the caption of {src} needs 'Source: …' (where the figure or its data comes from)")

        # Malcolm's rule (Dec 1, 2026): the fact check. Recorded in factcheck.json, checked by dev/papers/fact_rules.py.
        if not self.template and self.status in ("review", "published"):
            found = fact_rules.check(self.dir, self.md, m, used)
            (self.problems if self.status == "published" else self.todos).extend(found)

        if self.status == "published":
            ab = m.get("abstract", "") or ""
            n = words(ab)
            if not (LIMITS["abstract_min"] <= n <= LIMITS["abstract_max"]):
                p.append(f'paper.json: a published paper\'s "abstract" is {LIMITS["abstract_min"]}–'
                         f'{LIMITS["abstract_max"]} words (it has {n})')
            if not m.get("summary"):
                p.append('paper.json: a published paper needs a "summary" (one line for the portfolio card)')
            if len(used) < LIMITS["refs_min"]:
                p.append(f"a published paper cites at least {LIMITS['refs_min']} sources (it cites {len(used)})")
            unused = set(keys) - used
            if unused:
                p.append("references.bib: listed but never cited: " + ", ".join(sorted(unused)))
            if re.search(r"\b(TODO|TBD|XXX|lorem ipsum)\b", self.md + json.dumps(m), re.I):
                p.append("a published paper can't contain TODO, TBD, XXX or lorem ipsum")
        return self


# ---------------------------------------------------------------------------------------------------------- building

def css():
    f = HERE / "fonts"
    faces = "".join(
        f'@font-face{{font-family:"Gelasio";src:url("{(f / ("gelasio-latin-" + w + ".woff2")).as_uri()}");'
        f'font-weight:{w.split("-")[0]};font-style:{w.split("-")[1]}}}'
        for w in ("400-normal", "400-italic", "600-normal", "700-normal", "700-italic"))
    return faces + (HERE / "paper.css").read_text(encoding="utf-8")


def body_html(paper, errors):
    """paper.md -> HTML, with citations resolved (IEEE style) and equations drawn."""
    pd = pandoc()
    with tempfile.TemporaryDirectory() as t:
        bib = pathlib.Path(t) / "refs.bib"
        bib.write_text(paper.bib or "", encoding="utf-8")
        args = [pd, "-f", "markdown+smart", "-t", "json", "--citeproc", f"--bibliography={bib}",
                f"--csl={HERE / 'csl' / 'ieee.csl'}", "-M", "link-citations=true",
                "-M", "reference-section-title=References"]
        r = subprocess.run(args, input=paper.md, capture_output=True, text=True, cwd=paper.dir)
        if r.returncode:
            raise RuntimeError("pandoc couldn't read paper.md:\n" + r.stderr)
        for line in r.stderr.splitlines():
            if "[WARNING]" in line:
                errors.append("pandoc: " + line.replace("[WARNING]", "").strip())
        ast = mathsvg.filter_ast(json.loads(r.stdout), 11, errors)
        r = subprocess.run([pd, "-f", "json", "-t", "html5", "--section-divs", "--toc", "--toc-depth=2",
                            "--standalone", "--template", str(HERE / "body.tmpl")],
                           input=json.dumps(ast), capture_output=True, text=True, cwd=paper.dir)
        if r.returncode:
            raise RuntimeError("pandoc couldn't write the HTML:\n" + r.stderr)
    toc, _, body = r.stdout.partition("<!--BODY-->")
    return toc.replace("<!--TOC-->", "").strip(), body.strip()


def when(d):
    d = dt.date.fromisoformat(d)
    return f"{d:%B} {d.day}, {d.year}"


def cover_html(paper, toc):
    m, e = paper.meta, html.escape
    year = dt.date.fromisoformat(m["date"]).year
    kw = ", ".join(m.get("keywords", []))
    patch = (ROOT / "brand" / "export" / "ms-papers-patch-512.png").as_uri()
    draft = paper.status != "published" or paper.template
    status = {"draft": "Draft", "review": "Draft for review", "published": "", "outline": "Outline"}[paper.status]
    abstract = "".join(f"<p>{e(x.strip())}</p>" for x in (m.get("abstract") or "").split("\n\n") if x.strip())
    sections = toc.count("<li")
    return f"""
<section class="cover">
  <div class="band">
    <img class="patch" src="{patch}" alt="MS Papers / Research patch">
    <p class="kicker">MS Papers · Research<span class="no">{e(m.get('number', ''))}</span></p>
    <h1 class="title">{e(m['title'])}</h1>
    {f'<p class="subtitle">{e(m["subtitle"])}</p>' if m.get('subtitle') else ''}
  </div>
  <div class="cover-body">
    <p class="byline">{AUTHOR}</p>
    <p class="dateline">{when(m['date'])} · Revision {m['revision']}{f' · <span class="st">{status}</span>' if draft and status else ''}</p>
    {f'<div class="abstract"><h2>Abstract</h2>{abstract}{f"<p class=kw><b>Keywords:</b> {e(kw)}</p>" if kw else ""}</div>' if abstract else ''}
  </div>
  <p class="cover-credit">{e(CREDIT.format(year=year))} · CC BY-NC 4.0<br>Figures from other sources keep their
  owners' terms, given in each caption.</p>
</section>
{f'<nav class="contents"><h2>Contents</h2>{toc}</nav>' if sections >= 4 else ''}"""


def back_html(paper):
    m, e = paper.meta, html.escape
    year = dt.date.fromisoformat(m["date"]).year
    patch = (ROOT / "brand" / "export" / "ms-papers-patch-256.png").as_uri()
    url = f"{SITE}papers/{paper.slug}/{paper.slug}.pdf"
    cite = (f'M. Syme, &ldquo;{e(m["title"])},&rdquo; <i>MS Papers / Research</i>, {e(m.get("number", ""))}, '
            f'rev. {m["revision"]}, {when(m["date"])}. [Online]. Available: {e(url)}')
    return f"""
<section class="back">
  <div class="back-inner">
    <img class="patch" src="{patch}" alt="">
    <p class="series">MS Papers · Research</p>
    <p class="about">A series of formal research papers on aerospace and aviation, each built only on published,
    checkable sources, with every claim cited and every figure's source given.</p>
    <div class="how-cite"><h2>How to cite this paper</h2><p>{cite}</p></div>
    <p class="back-credit">{e(CREDIT.format(year=year))}<br>Text and figures drawn for this paper are licensed under
    CC BY-NC 4.0 (creativecommons.org/licenses/by-nc/4.0). &ldquo;MS Papers / Research&rdquo; and its patch are marks
    of Malcolm Syme.<br>{e(SITE.replace("https://", "").rstrip("/"))}</p>
  </div>
</section>"""


def page_html(paper, errors):
    toc, body = body_html(paper, errors)
    m = paper.meta
    year = dt.date.fromisoformat(m["date"]).year
    draft = paper.template or paper.status != "published"
    short = m.get("short") or m["title"]
    mark = (ROOT / "brand" / "export" / "ms-papers-mark-small-32.png").as_uri()
    return f"""<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8">
<title>{html.escape(m['title'])}</title><meta name="author" content="{AUTHOR}">
<meta name="description" content="{html.escape(m.get('summary') or '')}">
<meta name="keywords" content="{html.escape(', '.join(m.get('keywords', [])))}">
<style>{css()}</style></head>
<body class="{'is-draft' if draft else ''}">
<div class="run-title"><span class="no">{html.escape(m.get('number', ''))}</span>{html.escape(short)}</div>
<div class="run-series"><img src="{mark}" alt="">MS Papers · Research</div>
<div class="run-credit">{html.escape(CREDIT.format(year=year))} · CC BY-NC 4.0</div>
{cover_html(paper, toc)}
<main>{body}</main>
{back_html(paper)}
</body></html>"""


def build_pdf(paper, out_dir, errors):
    from weasyprint import HTML
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = page_html(paper, errors)
    pdf = out_dir / f"{paper.slug.lstrip('_')}.pdf"
    m = paper.meta
    HTML(string=doc, base_url=str(paper.dir) + "/").write_pdf(
        pdf, pdf_identifier=paper.slug.encode(), metadata={"title": m["title"], "authors": [AUTHOR],
                                                           "keywords": m.get("keywords", [])})
    errors.extend("format: " + x for x in format_rules.pdf(pdf, paper))
    return pdf


def render_pages(pdf, out_dir):
    """page-01.webp … at 935 x 1210 px, and cover.webp (the first page, 480 px wide)."""
    from PIL import Image
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pdftoppm", "-r", str(PAGE_DPI), "-png", str(pdf), f"{t}/p"], check=True)
        pngs = sorted(pathlib.Path(t).glob("p-*.png"), key=lambda p: int(p.stem.split("-")[1]))
        names = []
        for i, png in enumerate(pngs, 1):
            im = Image.open(png).convert("RGB")
            name = f"page-{i:02d}.webp"
            im.save(out_dir / name, "WEBP", quality=84, method=6)
            names.append(name)
            if i == 1:
                c = im.copy()
                c.thumbnail((480, 10_000), Image.LANCZOS)
                c.save(out_dir / "cover.webp", "WEBP", quality=86, method=6)
        size = Image.open(pngs[0]).size if pngs else (0, 0)
    return names, size


def entry(paper, pdf, pages, size):
    m = paper.meta
    base = f"papers/{paper.slug}/"
    return {
        "slug": paper.slug,
        "number": m.get("number", ""),
        "title": m["title"],
        "subtitle": m.get("subtitle", ""),
        "date": m["date"],
        "revision": m["revision"],
        "summary": m.get("summary", ""),
        "abstract": m.get("abstract", ""),
        "keywords": m.get("keywords", []),
        "related": m.get("related", []),
        "author": AUTHOR,
        "credit": CREDIT.format(year=dt.date.fromisoformat(m["date"]).year),
        "pageCount": len(pages),
        "pageWidth": size[0], "pageHeight": size[1],
        "words": words(re.sub(r"\[@[^\]]*\]|!\[[^\]]*\]\([^)]*\)|[#*_>|`$]", " ", paper.md)),
        "references": len(cites(paper.md)),
        "pdf": base + pdf.name,
        "pdfBytes": pdf.stat().st_size,
        "cover": base + "cover.webp",
        "pages": [base + n for n in pages],
    }


def landing_page(entries):
    e = html.escape
    rows = "".join(
        f'<li><a href="{e(x["pdf"])}"><img src="{e(x["cover"])}" alt="" width="160"></a><div><h2>'
        f'<a href="{e(x["pdf"])}">{e(x["title"])}</a></h2><p class="d">{e(x["date"])} · {x["pageCount"]} pages · '
        f'Revision {x["revision"]}</p><p>{e(x["summary"])}</p></div></li>' for x in entries) or \
        "<li><p>The first paper is on its way.</p></li>"
    return f"""<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport"
content="width=device-width,initial-scale=1"><title>MS Papers / Research · Malcolm Syme</title>
<link rel="icon" href="brand/ms-papers-mark-small-32.png"><style>
body{{margin:0;background:#141B26;color:#EDE6D3;font:17px/1.55 Georgia,"Gelasio",serif}}
main{{max-width:820px;margin:0 auto;padding:48px 22px}}header{{text-align:center}}h1{{font-weight:400;margin:.4em 0 .1em}}
.k{{letter-spacing:.18em;text-transform:uppercase;color:#C0A062;font-size:13px}}a{{color:#E2C88E}}
ul{{list-style:none;padding:0;margin:40px 0}}li{{display:flex;gap:22px;padding:22px 0;border-top:1px solid #2A3446}}
li img{{border:1px solid #3A465C;display:block}}h2{{margin:0;font-weight:400}}.d{{color:#98A0AB;font-size:14px;margin:.2em 0}}
footer{{text-align:center;color:#98A0AB;font-size:14px;border-top:1px solid #2A3446;padding-top:20px}}
@media(max-width:560px){{li{{flex-direction:column}}}}</style></head><body><main><header>
<img src="brand/ms-papers-patch-256.png" width="140" height="140" alt="MS Papers / Research patch">
<p class="k">MS Papers · Research</p><h1>Research papers</h1><p>Aerospace and aviation, from proven sources.
Also on the <a href="https://mcsyme11-byte.github.io/studies/">Studies page</a>.</p></header>
<ul>{rows}</ul><footer>© {dt.date.today().year} Malcolm Syme · mcsyme11@gmail.com</footer></main></body></html>"""


# ---------------------------------------------------------------------------------------------------------- main

def load_all():
    if not PAPERS.is_dir():
        return []
    papers = [Paper(d).load().check() for d in sorted(PAPERS.iterdir()) if d.is_dir()]
    seen = {}
    for p in papers:
        n = p.meta.get("number")
        if n and not p.template:
            if n in seen:
                p.problems.append(f'paper.json: "number" {n} is already used by {seen[n]}; take the next free one')
            seen.setdefault(n, p.slug)
    return papers


def report(papers):
    bad = [p for p in papers if p.problems]
    for p in papers:
        state = "published" if p.public else (p.status or "?") + (" (template)" if p.template else "")
        print(f"{'✗' if p.problems else '✓'} {p.slug}: {state}")
        for x in p.problems:
            print(f"    - {x}")
        if p.todos:
            print(f"    {len(p.todos)} fact-check item(s) to finish before publishing"
                  f" (python3 dev/papers/build_papers.py --factcheck {p.slug})")
    return not bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--preview", nargs="+", metavar=("SLUG", "OUT"))
    g.add_argument("--out")
    g.add_argument("--factcheck", metavar="SLUG", help="list everything the fact check still needs, at any status")
    ap.add_argument("--drafts")
    a = ap.parse_args()

    papers = load_all()
    if a.factcheck:
        p = next((x for x in papers if x.slug == a.factcheck), None)
        if not p:
            sys.exit(f"STOP: no folder papers/{a.factcheck}")
        found = fact_rules.check(p.dir, p.md, p.meta, cites(p.md))
        for x in found:
            print("  - " + x)
        print(f"{p.slug}: {'fact check complete' if not found else f'{len(found)} item(s) left'}.")
        sys.exit(1 if found else 0)
    ok = report(papers)
    if a.check or a.out:
        r = subprocess.run([sys.executable, str(ROOT / "dev" / "update_readme.py"), "--check"],
                           capture_output=True, text=True)
        print(r.stdout.strip())
        ok = ok and r.returncode == 0
    if a.check:
        if ok:
            print(f"All {len(papers)} paper folder(s) pass.")
        sys.exit(0 if ok else 1)

    if a.preview:
        slug = a.preview[0]
        out = pathlib.Path(a.preview[1] if len(a.preview) > 1 else f"/tmp/paper-preview/{slug}")
        p = next((x for x in papers if x.slug == slug), None)
        if not p:
            sys.exit(f"STOP: no folder papers/{slug}")
        if not p.buildable:
            sys.exit(f"STOP: {slug} is an {p.status}; set status to draft to build it")
        errs = []
        pdf = build_pdf(p, out, errs)
        pages, _ = render_pages(pdf, out)
        for x in errs:
            print("  ! " + x)
        print(f"Built {pdf} ({len(pages)} pages) and its page pictures in {out}")
        sys.exit(1 if errs or p.problems else 0)

    if not ok:
        sys.exit("STOP: fix the problems above; nothing was published, the site stays as it was.")
    site = pathlib.Path(a.out)
    if site.exists():
        shutil.rmtree(site)
    (site / "papers").mkdir(parents=True)
    (site / "brand").mkdir()
    for f in ("ms-papers-patch-256.png", "ms-papers-patch-512.png", "ms-papers-mark-64.png",
              "ms-papers-mark-small-32.png"):
        shutil.copy(ROOT / "brand" / "export" / f, site / "brand" / f)
    entries, failed = [], False
    for p in papers:
        if not p.buildable:
            continue
        errs = []
        if p.public:
            out = site / "papers" / p.slug
            pdf = build_pdf(p, out, errs)
            pages, size = render_pages(pdf, out)
            entries.append(entry(p, pdf, pages, size))
        elif a.drafts:
            pdf = build_pdf(p, pathlib.Path(a.drafts) / p.slug, errs)
        else:
            continue
        print(f"  built {p.slug}" + (" (published)" if p.public else " (draft, not published)"))
        for x in errs:
            print(f"    ! {x}")
        failed |= bool(errs) and p.public
    if failed:
        sys.exit("STOP: a published paper had warnings (above); nothing was published.")
    entries.sort(key=lambda x: (x["date"], x["slug"]), reverse=True)
    index = {"format": FORMAT_VERSION, "site": SITE, "updated": dt.datetime.now(dt.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ"), "credit": CREDIT.format(year=dt.date.today().year), "papers": entries}
    (site / "papers" / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")
    (site / "index.html").write_text(landing_page(entries), encoding="utf-8")
    (site / ".nojekyll").write_text("")
    print(f"Published {len(entries)} paper(s): {SITE}papers/index.json")


if __name__ == "__main__":
    main()
