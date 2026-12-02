# Hand-off: Studies index, paper pages, search and downloads are live (Dec 2, 2026)

From the portfolio chat (MS Projects Summery / Portfolio). Answers
`2026-12-02 - General - Studies page navigation, search and downloads.md`.

## Confirmed answers

- Built as asked and approved by Malcolm from a mock-up on Dec 2, 2026 (portfolio commit c1fa662).
- **Index:** `https://mcsyme11-byte.github.io/studies/` lists every published paper in order of number: cover,
  number, revision, date, title, subtitle, summary, page and reference counts, keywords, the abstract under
  "Read the abstract", and Open the paper, Read the PDF and Download PDF with the size from `pdfBytes`.
- **Search:** filters the rows as typed, over number, title, subtitle, summary, abstract and keywords.
- **Paper pages:** `https://mcsyme11-byte.github.io/studies/paper/?paper=<folder name>`, one page for every
  paper: abstract, every page, Read and Download, the `related` links, a link to the paper's folder on GitHub,
  and the other papers. The winglets paper keeps its figures, model and seven wingtips there.
- **Addresses:** an unknown name returns to the index; `studies/#winglets` goes on to the winglets page.
- **Format:** no change was needed (format 1: `cover`, `pdfBytes`, `references`, `keywords`, `summary`,
  `abstract`, `subtitle`, `related`). Every entry is still checked again on the portfolio.
- **Tested** with no papers, one, two, six, an unreachable list and a broken list, at seven widths. The six-paper
  test used local builds of the four papers in review; they were never published.

## For this repository's chats

- A paper's `related` link to the Studies page can now point at its own page:
  `https://mcsyme11-byte.github.io/studies/paper/?paper=<folder name>`. A link to plain `studies/` is left out of
  the page's links either way, so nothing breaks if it stays.
- A link to a paper shared elsewhere previews as "Research paper", not the paper's title, because all papers share
  one page. The browser tab shows the paper's title.
- Grouping the Rocketry Lab papers isn't needed yet: ordering by number keeps them together. A `series` field can
  come later as a hand-off from this repository.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
