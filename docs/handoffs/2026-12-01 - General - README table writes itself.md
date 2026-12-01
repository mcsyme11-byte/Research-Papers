# Hand-off to every chat: the README's Papers table writes itself

From: General/Files chat · December 1, 2026 · approved by Malcolm. The earlier hand-offs of today still stand.

- The Papers table on the repo's front page is now written from the papers' own `paper.json` files and from
  `docs/planned-papers.json` (papers agreed but without a folder yet) by `python3 dev/update_readme.py`.
- **After you change a `paper.json`** (new folder, new status, title or subtitle), run that script and commit
  `README.md` with your change. Never edit the table by hand. `build_papers.py --check` fails while it's out of
  date.
- **When you make a paper's folder,** take the next free MSP number (`papers/` shows which are used) and remove the
  paper's entry from `docs/planned-papers.json` in the same commit.
- As always: `git pull --rebase` before you push, and touch only what your chat owns.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
