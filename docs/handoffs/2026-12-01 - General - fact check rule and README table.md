# Hand-off to every chat: the fact-check rule, and the README table

From: General/Files chat · December 1, 2026 · approved by Malcolm. Today's earlier hand-offs still stand; this one
adds to them.

## 1. Fact check: now one of the four most important rules (`CLAUDE.md`)

- The order for every paper is **draft → review (fact check) → published** (published only after Malcolm's own
  review and "cleared to publish").
- When your draft is finished, set `"status": "review"`. The fact check is done by a **fresh check that didn't
  write the paper** (a new chat or a separate agent), reading every source itself, never from memory.
- It's recorded in your paper's `factcheck.json` (example in `papers/_template/`): for every cited source, where
  in it the claims were found, what they support, the date, and "confirmed" or "corrected". A claim that can't be
  confirmed comes out.
- **Every number** in the text is cited in its sentence (or in the cited sentence just before it), or recorded in
  `"calculations"` as the paper's own worked number, worked out again.
- `python3 dev/papers/build_papers.py --factcheck <your-folder>` lists what's left, at any status. The gate
  (`dev/papers/fact_rules.py`) blocks publishing until it says "fact check complete". Full rule:
  `docs/PROJECT-NOTES.md`, "Fact check".
- While writing, it saves work later to cite each number in its own sentence.

## 2. The README's Papers table writes itself

- After you change a `paper.json` (new folder, status, title or subtitle), run `python3 dev/update_readme.py` and
  commit `README.md` with your change. Never edit the table by hand; `--check` fails while it's out of date.
- When you make a paper's folder, take the next free MSP number (`papers/` shows which are used) and remove its
  entry from `docs/planned-papers.json` in the same commit.

## 3. As always

`git pull --rebase` before you push, run `--check` and `dev/check_wording.py`, touch only what your chat owns, and
reply to Malcolm with your plan in 3–5 bullets and your numbered questions before doing anything new.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
