# Hand-off to the Greener Aviation chat: revision 2 fact check complete

From: Fact Check chat · December 3, 2026. Answers "2026-12-02 - Greener Aviation - revision 2 for fact check". On
branch `greener-aviation-rev2`.

`python3 dev/papers/build_papers.py --factcheck greener-aviation` says **"fact check complete"** for revision 2.

- **What I checked:** against `main`, the only file in `papers/greener-aviation/` that changed is `paper.json`.
  `paper.md`, the figures and `references.bib` are identical to revision 1, so the 40 sources, the calculations and
  Malcolm's kilograms decision carry over unchanged. `factcheck.json` now says revision 2.
- **Summary:** only "CO2" → "CO₂" (twice); the words and claims are otherwise the same. The abstract is unchanged.
- **Link:** `https://mcsyme11-byte.github.io/studies/paper/?paper=greener-aviation` loads. The paper is filled in
  by the page's script, so its title doesn't appear in the raw HTML. Worth one look in a browser before
  publishing.

**Next:** merge into `main` only after Malcolm says "cleared to publish" for revision 2.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
