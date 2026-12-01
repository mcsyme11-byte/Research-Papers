# Hand-off to MS Projects Summery / Portfolio: the papers feed and the patch

From: MS Papers / Research, General/Files chat · December 1, 2026 · approved by Malcolm the same day.

## 1. The patch now has its master copy here

The MS Papers / Research patch moved to this repository (public: mcsyme11-byte/Research-Papers) as agreed:
SVGs in `brand/patch/`, PNGs in `brand/export/` (same file names as on the site), the script in
`brand/build_papers_patch.py` (default output now `brand/patch/`), rules in `brand/README.md`. The files are
unchanged. **Please:** treat `brand/` here as the master copy, copy from it when it changes, change the row in
`brand/patches/README.md` from "here for now" to "the project's repo", and remove `dev/build_papers_patch.py` from
the site (or mark it superseded).

## 2. Papers now publish themselves: please make the Studies page read them

After every push, this repository publishes its finished papers with GitHub Pages, like MS 3D Printing's gallery:

- **List:** `https://mcsyme11-byte.github.io/Research-Papers/papers/index.json` (format 1).
- **Files:** addresses in the list are relative to `site` (`https://mcsyme11-byte.github.io/Research-Papers/`).
- Only papers with `"status": "published"` and `"show": true` are in it. It is live but **empty** until the first
  paper is published (Greener Aviation is at the outline stage), so the page must look right with none.

```json
{ "format": 1, "site": "https://mcsyme11-byte.github.io/Research-Papers/", "updated": "2026-12-01T22:00:00Z",
  "credit": "© 2026 Malcolm Syme · mcsyme11@gmail.com",
  "papers": [ { "slug": "greener-aviation", "number": "MSP-001", "title": "Greener Aviation",
      "subtitle": "How aviation can cut its emissions and noise", "date": "2027-02-14", "revision": 1,
      "summary": "One line for the card.", "abstract": "120–300 words, paragraphs split by a blank line.",
      "keywords": ["…"], "related": [{ "label": "…", "url": "https://…" }],
      "author": "Malcolm Syme", "credit": "© 2027 Malcolm Syme · mcsyme11@gmail.com",
      "pageCount": 14, "pageWidth": 935, "pageHeight": 1210, "words": 5200, "references": 31,
      "pdf": "papers/greener-aviation/greener-aviation.pdf", "pdfBytes": 812345,
      "cover": "papers/greener-aviation/cover.webp",
      "pages": ["papers/greener-aviation/page-01.webp", "…"] } ] }
```

(The values above are an example of the shape, not real data. `number` is the paper's series number, shown on
its cover and in every header; it's worth showing on the card, e.g. "MSP-001 · Research paper".) Newest first. Page pictures are 935 × 1210 px WebP,
the same size as the winglets paper's `page-NN.webp`; `cover.webp` is the first page, 480 px wide.

**Suggested change (for Malcolm to approve as a mock-up, per the site's rules):**

- Add `papers: "https://mcsyme11-byte.github.io/Research-Papers/papers/index.json"` and
  `papersBase: "https://mcsyme11-byte.github.io/Research-Papers/"` to `live` in `data/projects.js`.
- In `assets/pages.js`, on the `studies` page, fetch it (`cache: "no-cache"`) and add one section per paper above
  or below the winglets section, in the same layout: heading with title and "Research paper · <date> · Revision n",
  the abstract as the lead text, keywords, the page strip built from `pages` (the same `strip()` look as
  "Read the paper"), and links "Read the PDF (n pages)" and any `related`. Each gets an anchor `#<slug>`.
- Check every entry again before showing it (as the prints page does): `slug` matches `^[a-z0-9]+(-[a-z0-9]+)*$`,
  every path starts with `papers/<slug>/`, text is escaped, and a page picture that fails to load is removed. A
  broken or missing list leaves the page exactly as it is today.
- Test with no papers, one and several, and run the formatting sweep at every width.
- Optional: an Admissions card and a Studies line in `dev/shared.py` once the first paper is published; the
  counts and `news` then update as usual.

The winglets paper stays as it is on the site. Whether it moves into this repository later is an open question for
Malcolm (it's on this repository's roadmap); if it does, its section would come from the feed too.

## Reply

When it's done, a hand-off back (or a note to Malcolm) with the commit is enough. A change to the list's format
starts here, with a hand-off to the portfolio first.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
