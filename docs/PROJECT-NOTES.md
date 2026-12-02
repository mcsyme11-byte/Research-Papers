# Project notes: format, style and decisions

The shared format every paper follows. Decisions are dated; a newer hand-off in `docs/handoffs/` overrides them.

## A paper's folder

Copy `papers/_template/` to `papers/<paper-name>/` (lowercase words joined by hyphens, e.g. `greener-aviation`).
The folder name becomes the paper's web address, so it never changes once the paper is published.

| File | What goes in it |
|---|---|
| `paper.json` | Number (MSP-001…), title, short title (page header), subtitle, date, revision, status, show, cleared (date Malcolm cleared it), one-line summary, abstract, keywords, related links |
| `paper.md` | The text, in Markdown, from the first section to the conclusion. No title, abstract or reference list: those are added automatically |
| `references.bib` | Every source, in BibTeX |
| `figures/` | Every figure as a file; `figures/src/` keeps the script that drew any figure made for the paper |
| `factcheck.json` | The fact-check record (see "Fact check"); required before publishing |

## Status: the life of a paper

| Status | Meaning | Built? | Public? |
|---|---|---|---|
| `outline` | The outline is being agreed with Malcolm | No | No |
| `draft` | Being written | Yes, marked DRAFT, as a download on the GitHub run | No |
| `review` | Written; being fact-checked against its sources (`factcheck.json`) | Yes, marked "Draft for review" | No |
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

## Formatting: the paper's only job is plain text (Malcolm's rule, Dec 1, 2026)

Every paper looks the same because **the builder does all the formatting**. A paper's `paper.md` is plain
Markdown, and uses only these:

| To make | Write | Rule |
|---|---|---|
| A section | `# Heading` | Numbered automatically (1, 1.1, 1.1.1); `#`, `##`, `###` only, never skip a level; no number, bold or full stop in the heading |
| Emphasis | `*italic*`, `**bold**` | Sparingly, inside sentences; never a bold line as a heading |
| A list | `- point` or `1. point` | |
| A citation | `[@key]`, `[@a; @b]`, `[@key, p. 12]` | Every key in `references.bib` |
| An equation | `$…$` inline, `$$…$$` on its own line | TeX; `\dfrac` for full-size fractions; every symbol explained after |
| A figure | `![Caption. Source: …](figures/name.png)` | Caption ends with its source; raster figures at least 1200 px wide (or SVG); never write "Figure 1" |
| A table | pipe table, then `Table: Caption. Source: …` | Every table has a caption; never write "Table 1" |
| Key findings | `::: key-findings` … `:::` | Exactly one in a published paper, at the end of the introduction, 3–5 points |
| A quotation | `> text [@key]` | Short and rare |

Never in `paper.md`: HTML, styles, sizes, colours or fonts, horizontal lines, page breaks, a title, abstract or
reference list (the builder adds them). The template (`papers/_template/paper.md`) shows every element.

## The look (set by the builder, Dec 1, 2026; approved by Malcolm)

- **Page:** Letter, cream, navy text, brass rules, Gelasio throughout.
- **Cover:** a deep navy band across the top third with the patch, "MS PAPERS · RESEARCH | MSP-001", the title and
  subtitle, edged in brass; then the author, date and revision, the abstract with keywords, and at the foot the
  credit and licence.
- **Contents** page when a paper has four or more headings, with dotted leaders to page numbers.
- **Every page:** the header carries the paper number and short title (left) and the small patch with
  "MS PAPERS · RESEARCH" (right); the footer carries `© 2026 Malcolm Syme · mcsyme11@gmail.com · CC BY-NC 4.0`
  (left) and "page n of N" (right). Drafts are marked DRAFT in red.
- **Body:** numbered sections with brass numbers and a brass rule under each main heading; numbered figures and
  journal-style tables; IEEE citations; the Key findings box (cream, brass edge); the References list last.
- **Back page:** the patch, a line about the series, "How to cite this paper" (IEEE form, with the paper's
  address), the credit, the licence and the marks notice.
- The page pictures are 935 × 1210 px, the same size as the winglets paper's on the Studies page.
- The look lives in `dev/papers/paper.css`; a change to it starts as a mock-up Malcolm approves.

## Fact check (Malcolm's rule, Dec 1, 2026)

Nothing is published until every fact in it has been checked against its source. The order is always:
**draft → review (fact check) → published (only after Malcolm's review and "cleared to publish").**

**Rules: who checks, and how**

1. **A fresh check, not the writer.** The fact check is done by the **Fact Check chat**, which didn't write the
   paper, so the work isn't grading itself. It says so in `"checked_by"`. It changes only `factcheck.json`;
   anything in the paper that needs correcting goes to the paper's chat as a hand-off, and the check is redone
   once the paper's chat has fixed it.
2. **From the source, never from memory.** Open every source (the web page, the PDF, the book's page) and find
   each claim in it. A source that can't be opened is replaced with one that can, or its claims come out.
3. **Every source gets an entry** in `factcheck.json` → `"sources"`: `"where"` (page, section, table or page
   address where the claims were found), `"supports"` (what the paper uses it for), `"checked"` (date) and
   `"result"`:
   - the text matches the source → `"confirmed"`;
   - the text was wrong and has been fixed to match → `"corrected"`;
   - the claim can't be found or confirmed → it comes out of the paper (hand-off to the paper's chat), **unless
     Malcolm decides to keep it** as an estimate. Then the text must call it an estimate, and it's recorded under
     `"decisions"`: `"value"` (as written), `"claim"`, `"how"` (how it was estimated), `"marked"` (how the text
     says it's an estimate) and `"decided"` (the date of Malcolm's decision).
4. **Every number has a source.** A number in the text is cited in its own sentence, or in the cited sentence
   just before it in the same paragraph. A number the paper works out itself goes in `"calculations"` with
   `"value"` (exactly as written, e.g. `"161.3 m/s"`), `"how"` (the equation, script or table it comes from) and
   `"checked"`, after working it out again (run the script; redo the sum).
5. **Check the details, not just the gist:** numbers and units, dates, names, model designations, which aircraft
   or engine a figure belongs to, and that a quoted phrase is word for word.
6. **Figures:** check that the data drawn matches the source's numbers, and that the source in the caption is the
   one the data came from.
7. **A new revision needs a new fact check:** `"revision"` in `factcheck.json` must match `paper.json`. Only the
   changed parts need re-reading, but every entry's date is renewed once it's re-confirmed.

**Example**

```json
{ "revision": 1, "checked_by": "Independent check: a fresh chat that did not write the paper",
  "sources": { "icao2018": { "checked": "2027-01-10", "where": "Table 2, p. 14",
      "supports": "fuel burn of the A320 on a 500 nm trip", "result": "confirmed" } },
  "calculations": [ { "value": "3.16 kg", "how": "fuel-to-CO2 factor from the two sources in Section 2, rounded",
      "checked": "2027-01-10" } ] }
```

**The automatic gate** (`dev/papers/fact_rules.py`): runs on every `--check` and every push. While a paper is in
`review` it lists what's left; on a `published` paper anything missing stops publishing: a cited source with no
entry, an entry without a date, place, use or result, an entry for a source no longer cited, a revision mismatch,
or a number with no source. `python3 dev/papers/build_papers.py --factcheck <folder>` lists everything left at any
status. Never switch the gate off to get a paper through; if it's wrong, the General/Files chat fixes it.

## The automatic format check (Malcolm's rule, Dec 1, 2026)

`dev/papers/format_rules.py` runs on every `--check` (the text) and on every built PDF (on every push). On a
published paper any problem stops publishing; on a draft the problems are listed on the run. It checks:

- **The text:** everything in the Formatting table above (no HTML or styles, heading levels and numbering, fake
  headings, hand-written figure or table numbers, table captions, page breaks, the Key findings box).
- **The PDF:** every page Letter size; only the paper's fonts (a stray font means a missing character); the cover
  has the title, author, number and credit; every page between has the series name, credit, licence and page
  number; the last page is the back page; nothing runs past the margins; a published paper has no DRAFT mark and
  has its References; every raster figure is at least 1200 px wide.
- Together with the paper check (`paper.json` fields, number unique, citations, figure sources, abstract length,
  at least five sources, clearance), the fact-check gate (above) and the wording check (no personal details).

Never switch a check off to get a paper through. If a check is wrong, the General/Files chat fixes the check.

## On the portfolio (live Dec 2, 2026)

Published papers appear on the Studies index (`mcsyme11-byte.github.io/studies/`, with search, Read and Download
PDF) and each on its own page: `https://mcsyme11-byte.github.io/studies/paper/?paper=<folder-name>`. Use that
address when linking to a paper, including in `related`.

## Tools

- **Check before pushing:** `python3 dev/papers/build_papers.py --check` and `python3 dev/check_wording.py`.
- **README Papers table:** `python3 dev/update_readme.py` rewrites it from every `paper.json` and from
  `docs/planned-papers.json` (papers agreed but without a folder yet). Run it after any change to either.
- **See a draft:** `python3 dev/papers/build_papers.py --preview <paper-name> <folder>` builds its PDF and page
  pictures and prints the format check's result (needs `pip install -r dev/papers/requirements.txt` and
  `poppler-utils`).
- **Published list format** (`papers/index.json`, format 1): `format`, `site`, `updated`, `credit` and `papers`,
  newest first; each paper has `slug`, `number`, `title`, `subtitle`, `date`, `revision`, `summary`, `abstract`,
  `keywords`, `related`, `author`, `credit`, `pageCount`, `pageWidth`, `pageHeight`, `words`, `references`, `pdf`,
  `pdfBytes`, `cover` and `pages` (addresses relative to `site`). A change to the format goes to the portfolio chat
  as a hand-off first.

## Decisions

- **Dec 1, 2026:** one public repository for all papers (`Research-Papers`); papers published through GitHub Pages
  and read by the portfolio, like MS 3D Printing's gallery; licence CC BY-NC 4.0 with the name, patch and tools
  excluded; IEEE citations; the patch adopted from the portfolio as this repository's master copy.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
