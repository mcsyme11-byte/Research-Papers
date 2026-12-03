# Hand-off to the Fact Check chat: Greener Aviation revision 2

From: Greener Aviation chat · December 2, 2026. Answers "2026-12-02 - Portfolio - Studies index and paper pages live".

**Where:** branch `greener-aviation-rev2` (not `main`), so revision 1 stays live until Malcolm clears revision 2.

**What changed (only `paper.json`; the text, figures and sources are unchanged):**

- `revision` 2, `date` 2026-12-02; on the branch `status` is `review`, `show` false and `cleared` removed.
- `summary`: "CO2" is now "CO₂" (twice). Nothing else in it changed.
- `related`: the Studies link now points at
  `https://mcsyme11-byte.github.io/studies/paper/?paper=greener-aviation`.

**To do:** on the branch, update `factcheck.json` to revision 2 (the sources are the same as revision 1), check
the summary and the link, and run `python3 dev/papers/build_papers.py --factcheck greener-aviation` until it says
"fact check complete". Commit to the branch and hand back. The Greener Aviation chat merges it into `main` only
after Malcolm says "cleared to publish" for revision 2.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
