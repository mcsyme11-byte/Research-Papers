"""MS Papers / Research · the automatic format check.

Every paper passes this before it can be published, so a formatting slip is caught even if nobody spots it.
build_papers.py runs it twice:
  markdown(text)   on paper.md, with every --check and on every push (a problem blocks the push's publishing);
  pdf(file, paper) on every built PDF: page size, fonts, header and footer on every page, nothing off the page,
                   cover, contents and back page in place, no DRAFT mark on a published paper.
On a published paper, any problem stops publishing; on a draft, problems are listed on the run.

The rules are written out in docs/PROJECT-NOTES.md ("Formatting: the paper's only job is plain text").

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import pathlib
import re
import subprocess

ALLOWED_DIVS = {"key-findings"}
LETTER = (612.0, 792.0)          # points
FONTS_OK = ("Gelasio", "DejaVu-Sans-Mono", "DejaVuSansMono")
MIN_RASTER_PX = 1200             # a raster figure (PNG/JPG) is at least this wide, so it prints sharp
EDGE_PT = 18                     # nothing may come closer than this to the top or bottom edge
SIDE_PT = 22 / 25.4 * 72 - 2    # nor past the 22 mm side margins (with 2 pt to spare)


def _strip_code(md):
    md = re.sub(r"```.*?```", "", md, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", md)


def markdown(md, published):
    """Problems with how paper.md is written. The text carries no formatting of its own."""
    p = []
    body = re.sub(r"<!--.*?-->", "", _strip_code(md), flags=re.S)
    lines = body.splitlines()

    if re.search(r"</?[a-zA-Z][a-zA-Z0-9]*(\s[^>]*)?>", body):
        p.append("format: no HTML in paper.md (the builder sets the look; write plain Markdown)")
    if re.search(r"\{[^}\n]*(style|width|height|color|font)\s*=", body):
        p.append("format: no sizes, colours, fonts or styles in paper.md")
    for m in re.finditer(r"^:::+\s*\{?\.?([\w-]*)", body, re.M):
        if m.group(1) and m.group(1) not in ALLOWED_DIVS:
            p.append(f"format: the box '::: {m.group(1)}' isn't one of the paper's boxes ({', '.join(ALLOWED_DIVS)})")

    last = 0
    for line in lines:
        h = re.match(r"^(#{1,6})\s+(.*)", line)
        if not h:
            continue
        level, text = len(h.group(1)), h.group(2).strip()
        if level > 3:
            p.append(f"format: '{text}' is a level-{level} heading; papers use #, ## and ### only")
        if level > last + 1:
            p.append(f"format: '{text}' skips a heading level (a ### needs a ## above it)")
        if re.match(r"^(\d+(\.\d+)*\.?|[IVX]+\.|[A-Z]\.)\s", text):
            p.append(f"format: '{text}' is numbered by hand; headings are numbered automatically")
        if re.search(r"[*_]{2}|`", text):
            p.append(f"format: '{text}': no bold, italics or code in headings")
        if text.endswith((".", ":")):
            p.append(f"format: '{text}': headings don't end with a full stop or colon")
        last = level
    if re.search(r"^\s*(\*\*|__)[^*_\n]+(\*\*|__)\s*$", body, re.M):
        p.append("format: a line in bold on its own is a fake heading; use #, ## or ###")
    if re.search(r"^\s*(Figure|Fig\.|Table)\s+\d+[.:]", body, re.M | re.I):
        p.append("format: figures and tables are numbered automatically; don't write 'Figure 1.' or 'Table 1.'")
    if re.search(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$", body, re.M):
        p.append("format: no horizontal lines; start a new section instead")
    if re.search(r"\\(newpage|pagebreak|clearpage)", body):
        p.append("format: no manual page breaks; the builder lays out the pages")

    # every table has a caption line ("Table: …") just before or after it
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            before = next((x for x in reversed(lines[:i]) if x.strip()), "")
            after = next((x for x in lines[j:] if x.strip()), "")
            if not (before.startswith("Table:") or after.startswith("Table:")):
                p.append(f"format: the table starting '{lines[i].strip()[:40]}' has no 'Table: caption' line")
            i = j
        else:
            i += 1

    boxes = re.findall(r"^:::+\s*\{?\.?key-findings\}?\s*\n(.*?)^:::+\s*$", body, re.M | re.S)
    if published:
        if len(boxes) != 1:
            p.append("format: a published paper has exactly one Key findings box (::: key-findings)")
        else:
            n = len(re.findall(r"^\s*[-*]\s+\S", boxes[0], re.M))
            if not 3 <= n <= 5:
                p.append(f"format: the Key findings box has 3 to 5 points (it has {n})")
    return p


def _raster_widths(paper_dir, md):
    out = []
    try:
        from PIL import Image
    except ImportError:
        return out
    for src in re.findall(r"!\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)\s]+)", _strip_code(md)):
        f = paper_dir / src
        if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and f.is_file():
            with Image.open(f) as im:
                out.append((src, im.size[0]))
    return out


def pdf(path, paper):
    """Problems in a built PDF."""
    path, p = pathlib.Path(path), []
    m = paper.meta
    published = paper.status == "published" and not paper.template

    info = subprocess.run(["pdfinfo", "-f", "1", "-l", "9999", str(path)], capture_output=True, text=True).stdout
    sizes = re.findall(r"Page\s+\d+ size:\s+([\d.]+) x ([\d.]+)", info)
    pages = len(sizes)
    for k, (w, h) in enumerate(sizes, 1):
        if abs(float(w) - LETTER[0]) > 1 or abs(float(h) - LETTER[1]) > 1:
            p.append(f"page {k} isn't Letter size")
    if pages < 4:
        p.append(f"only {pages} pages: a paper has a cover, at least two pages of text and the back page")

    fonts = subprocess.run(["pdffonts", str(path)], capture_output=True, text=True).stdout.splitlines()[2:]
    for line in fonts:
        name = line.split()[0] if line.split() else ""
        if name and not any(ok in name for ok in FONTS_OK):
            p.append(f"an unexpected font is in the PDF ({name}): a character Gelasio doesn't have, or a style "
                     f"that sets its own font")

    def text(k):
        return subprocess.run(["pdftotext", "-layout", "-f", str(k), "-l", str(k), str(path), "-"],
                              capture_output=True, text=True).stdout

    cover = text(1) if pages else ""
    for need, what in ((m.get("title", "").split(":")[0][:40], "the title"), ("Malcolm Syme", "the author"),
                       (m.get("number", "MSP-"), "the paper's number"), ("mcsyme11@gmail.com", "the credit")):
        if need and need.upper() not in cover.upper().replace("\n", " "):
            p.append(f"the cover is missing {what}")
    for k in range(2, pages):
        t = text(k)
        for need, what in (("Malcolm Syme", "the credit"), ("mcsyme11@gmail.com", "the credit's e-mail"),
                           (f"of {pages}", "its page number"), ("MS PAPERS", "the series name in the header"),
                           ("CC BY-NC", "the licence")):
            if need not in t:
                p.append(f"page {k} is missing {what} ({need})")
    back = text(pages) if pages else ""
    if "HOW TO CITE" not in back.upper():
        p.append("the last page isn't the back page (How to cite this paper)")
    if published:
        alltext = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True).stdout
        if "DRAFT" in alltext or "Draft for review" in alltext:
            p.append("a published paper still says DRAFT")
        if "References" not in alltext:
            p.append("there's no References list")

    # nothing runs off the page or into the edge
    bbox = subprocess.run(["pdftotext", "-bbox", str(path), "-"], capture_output=True, text=True).stdout
    page_no = 0
    bad_pages = set()
    for line in bbox.splitlines():
        if "<page " in line:
            page_no += 1
            continue
        w = re.search(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', line)
        if w:
            x0, y0, x1, y1 = map(float, w.groups())
            if x0 < SIDE_PT or y0 < EDGE_PT or x1 > LETTER[0] - SIDE_PT or y1 > LETTER[1] - EDGE_PT:
                bad_pages.add(page_no)
    for k in sorted(bad_pages):
        p.append(f"page {k}: text runs past the margin or off the page (a long word, URL, table or equation)")

    for src, w in _raster_widths(paper.dir, paper.md):
        if w < MIN_RASTER_PX:
            p.append(f"figure {src} is {w} px wide; draw it at least {MIN_RASTER_PX} px wide (or as SVG) so it prints sharp")
    return p
