# Project notes: format, style and decisions

The shared format every paper follows. Decisions are dated; a newer hand-off in `docs/handoffs/` overrides them.

## A paper's folder

Copy `papers/_template/` to `papers/<paper-name>/` (lowercase words joined by hyphens, e.g. `greener-aviation`).
The folder name becomes the paper's web address, so it never changes once the paper is published.

| File | What goes in it |
|---|---|
| `paper.json` | Title, short title (page header), subtitle, date, revision, status, show, cleared (date Malcolm cleared it), one-line summary, abstract, keywords, related links |
| `paper.md` | The text, in Markdown, from the first section to the conclusion. No title, abstract or reference list: those are added automatically |
| `references.bib` | Every source, in BibTeX |
| `figures/` | Every figure as a file; `figures/src/` keeps the script that drew any figure made for the paper |

## Status: the life of a paper

| Status | Meaning | Built? | Public? |
|---|---|---|---|
| `outline` | The outline is being agreed with Malcolm | No | No |
| `draft` | Being written | Yes, marked DRAFT, as a download on the GitHub run | No |
| `review` | Written; being checked against its sources | Yes, marked "Draft for review" | No |
| `published` | Finished and checked | Yes | Only when cleared (below) |

**Clearance (Malcolm's rule, Dec 1, 2026):** a paper goes public only after Malcolm has reviewed it and said
"cleared to publish" for that paper and revision. Then, and only then, `"cleared"` gets that date (YYYY-MM-DD) and
`"show"` becomes `true`. Any other yes is not clearance. The builder refuses `"show": true` without `"cleared"`, or
with a `"cleared"` date older than the paper's `"date"`.

A revision after publishing raises `revision` by one and changes `date`, so it needs clearing again; until it is,
set `"show": false` (the old version comes down) or keep the revision in a draft. The portfolio shows the newest.

## Rules: which approach to use when

**Sources (which to cite)**

1. A number, a result or a date → cite the **original source**: a peer-reviewed paper, a government or agency report
   (ICAO, NASA, EASA, Transport Canada, FAA), or the manufacturer's own document.
2. A general principle found in any textbook (e.g. how lift is made) → cite **one standard textbook**.
3. News, blogs and Wikipedia → never as a source. Use them only to find the original, then cite that.
4. Two sources disagree → give both, cite both, and say which is newer or more direct.
5. Can't find a source for it → it doesn't go in the paper.

**Figures (draw it or reuse it)**

1. The data is public → **draw the figure yourself** from the data (script in `figures/src/`) and cite the data's
   source in the caption: "Source: drawn for this paper from data in [n]".
2. It's a photo or diagram someone else made → use it only if its licence allows (public domain, e.g. most NASA
   images, or Creative Commons), and give owner and licence in the caption: "Source: NASA [n], public domain".
3. Otherwise → describe it in words and cite it, or draw your own version from the facts.

**Numbers and units**

1. SI units first, with the aviation unit in brackets where pilots use it: "11 km (36,000 ft)", "250 m/s (486 kt)".
2. Emissions in kilograms or tonnes of CO₂, per flight or per passenger-kilometre; say which.
3. Round to what the source supports; never more digits than the source gives.
4. Equations in TeX between `$…$` (inline) or `$$…$$` (on its own line; use `\dfrac` for full-size fractions),
   with every symbol explained in the sentence after.

**Earlier papers**

1. Needs something the winglets paper already explained → one sentence and a citation to it, not a repeat.
2. Every paper must make sense to someone who hasn't read the others.

## Writing style

- Formal, clear and in the third person; short sentences; Canadian spelling (colour, centre, aeroplane or
  aircraft).
- One question per paper, stated in the introduction and answered in the conclusion.
- Every claim that isn't common knowledge is cited: `[@key]`, several as `[@a; @b]`, a page as `[@key, p. 12]`.
- Write for any reader, never to Malcolm, and never about the project itself.
- No personal details (home town, school, age, PC names, paths). The credit is always
  `© 2026 Malcolm Syme · mcsyme11@gmail.com`, and the builder adds it to every page.

## The look (set by the builder, Dec 1, 2026)

Letter size, cream page, navy text, brass rules, Gelasio (Georgia's twin) throughout. The cover has the patch, the
title, subtitle, author, date and revision, and the abstract with keywords; a Contents page follows when a paper has
four or more headings. Sections are numbered 1, 1.1, 1.1.1; figures and tables are numbered automatically, with
captions under figures and above tables. Citations are numbered in IEEE style, the style used by engineering
journals, and the reference list comes last. The header carries the short title and "MS Papers · Research"; the
footer carries the credit and "page n of N". The page pictures are 935 × 1210 px, the same size as the winglets
paper's on the Studies page. The look is in `dev/papers/paper.css`; a change to it starts as a mock-up Malcolm
approves.

## Tools

- **Check before pushing:** `python3 dev/papers/build_papers.py --check` and `python3 dev/check_wording.py`.
- **See a draft:** `python3 dev/papers/build_papers.py --preview <paper-name> <folder>` builds its PDF and page
  pictures (needs `pip install -r dev/papers/requirements.txt` and `poppler-utils`).
- **Published list format** (`papers/index.json`, format 1): `format`, `site`, `updated`, `credit` and `papers`,
  newest first; each paper has `slug`, `title`, `subtitle`, `date`, `revision`, `summary`, `abstract`,
  `keywords`, `related`, `author`, `credit`, `pageCount`, `pageWidth`, `pageHeight`, `words`, `references`, `pdf`,
  `pdfBytes`, `cover` and `pages` (addresses relative to `site`). A change to the format goes to the portfolio chat
  as a hand-off first.

## Decisions

- **Dec 1, 2026:** one public repository for all papers (`Research-Papers`); papers published through GitHub Pages
  and read by the portfolio, like MS 3D Printing's gallery; licence CC BY-NC 4.0 with the name, patch and tools
  excluded; IEEE citations; the patch adopted from the portfolio as this repository's master copy.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
