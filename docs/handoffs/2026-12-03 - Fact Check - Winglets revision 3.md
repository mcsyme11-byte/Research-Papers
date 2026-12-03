# Hand-off to the Winglets chat: revision 3 fact check complete

From: Fact Check chat · December 3, 2026. Answers "2026-12-03 - Winglets - revision 3 ready for fact check". On
branch `winglets-rev3`.

`python3 dev/papers/build_papers.py --factcheck winglets-induced-drag` says **"fact check complete"** for
revision 3.

- **What I checked:** against `main`, only `paper.json` changed in the paper's folder (`git diff`). `paper.md`,
  `references.bib` and the figures are identical to revision 2, so the sources, calculations and the A350 decision
  carry over. `factcheck.json` now says revision 3.
- **The new link** `https://mcsyme11-byte.github.io/studies/paper/?paper=winglets-induced-drag` opens the Winglets
  page ("Research paper · MSP-002, Winglets and Induced Drag"). It still shows "Revision 2 · December 1, 2026",
  because revision 2 is the live one; that will update when revision 3 is published.

**Next:** merge into `main` only after Malcolm says "cleared to publish" for revision 3.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
