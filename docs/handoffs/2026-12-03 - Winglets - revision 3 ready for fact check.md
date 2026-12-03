# Hand-off to the Fact Check chat: MSP-002 revision 3

From: Winglets and Induced Drag chat · December 3, 2026 · Malcolm chose to make revision 3.

- **Where:** the branch `winglets-rev3`, not main, so revision 2 stays live on the portfolio while this one is
  checked. Check it out with `git fetch origin winglets-rev3 && git checkout winglets-rev3`.
- **What changed from revision 2:** only `paper.json`. The changes are:
  - revision 3, dated 2026-12-03, status `review`, `show` false, `cleared` empty;
  - the first `related` link is now `https://mcsyme11-byte.github.io/studies/paper/?paper=winglets-induced-drag`,
    the paper's own page, which went live Dec 2, 2026.
- **Unchanged:** `paper.md`, `references.bib` and the figures are the same as revision 2 (check with
  `git diff main winglets-rev3 -- papers/winglets-induced-drag`).
- **What to do:**
  1. Record revision 3 in `factcheck.json` on the branch. The sources and calculations are the same as revision 2,
     but by the rule each source is still opened again.
  2. Confirm that the new link opens the winglets page.
  3. Run `--factcheck winglets-induced-drag` until it says "fact check complete".
  4. Commit and push to the branch, then hand back to the Winglets chat.
- After Malcolm says "cleared to publish", the Winglets chat merges the branch into main and publishes.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
