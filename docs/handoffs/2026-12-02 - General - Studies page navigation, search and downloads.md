# Hand-off to MS Projects Summery / Portfolio: Studies page navigation, search and PDF downloads

From: MS Papers / Research, General/Files chat · December 2, 2026 · requested by Malcolm.

## Where things stand (checked Dec 2, 2026)

- The published list (`/Research-Papers/papers/index.json`, format 1) holds two papers: Greener Aviation (MSP-001,
  revision 1, 17 pages) and Winglets and Induced Drag (MSP-002, revision 2, 14 pages).
- Rendered with that list, the Studies page shows both correctly: winglets in its own section, Greener Aviation in a
  new section, every page picture loads, the PDF links work, no console errors. Nothing needs fixing.
- Four more papers (the Rocketry Lab series, MSP-003 to MSP-006) are in review and will arrive over time, so the
  page will grow long. Malcolm wants better organisation.

## What Malcolm asked for (mock-up first, per the site's rules)

1. **PDF download buttons.** Next to "Read the PDF", a "Download PDF" button with the `download` attribute (the PDFs
   are on the same site, so it works), labelled with size, e.g. "Download PDF · 0.4 MB".
2. **Each paper on its own page.** Suggested: the Studies page becomes an index of paper cards (number, title,
   summary, date, revision, page count, keywords, cover picture `cover`), each linking to a paper page that
   shows the abstract, the page strip, Read and Download buttons and related links. Since the list is live, one
   page that reads `?paper=<slug>` (or `#<slug>`) and renders that entry is enough; keep every check the page
   already does, and send an unknown slug back to the index. Keep the winglets extras (the seven wingtips,
   renders) on its paper page.
3. **Search.** A search box on the index that filters the cards as you type, over number, title, subtitle,
   summary, abstract and keywords; a note when nothing matches; works with no list.
4. **Collapsible sections.** On the index, long text collapsed by default (e.g. abstract under "Read the abstract",
   using `<details>`); on a paper page, the page strip and related links in their own sections.
5. As always: test with none, one, several and a broken list, at every width, and keep the Alpha I math section.

## The list's format

No change is needed for any of this: every field above is already in format 1 (`cover`, `pdfBytes`, `keywords`,
`summary`, `abstract`). If grouping the Rocketry Lab papers together is wanted later, ask here first: adding a
`series` field would be a format change and comes as a hand-off from this repository.

## Reply

A hand-off back (or a note to Malcolm) with the commit is enough.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
