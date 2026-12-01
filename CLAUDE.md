# Instructions for Claude working in this repository

This repository is **MS Papers / Research**: Malcolm Syme's formal research papers on aerospace and aviation. Each
paper stands on its own, uses proven information only, and has full citations and sourced figures, written to a
professional standard for his portfolio's Studies page (mcsyme11-byte.github.io/studies/) and for university
applications. It is public. The work lives in the Claude project **"MS Papers / Research"**
(`docs/CLAUDE-PROJECT-SETUP.md`).

**Start every new chat here:** read `docs/PROJECT-NOTES.md` (the format, the rules for sources, figures and numbers,
and the decisions), `docs/ROADMAP.md` (every pending to-do, per paper) and the latest file in `docs/handoffs/`, if
any (its confirmed answers override older notes).

**Publishing is automatic.** After every push to main, `.github/workflows/publish.yml` runs the wording check,
checks every paper, builds each published paper's PDF and page pictures, and publishes them with GitHub Pages with
the list the portfolio reads: `https://mcsyme11-byte.github.io/Research-Papers/papers/index.json`. So: never build
or commit a PDF yourself (`*.pdf` is ignored); a paper is public only when its `paper.json` has
`"status": "published"`, `"show": true` and the date Malcolm cleared it in `"cleared"` (see the first rule below); and after pushing, check that the Publish run passed
(GitHub › Actions). The list's format belongs to this repository; a change to it goes to the portfolio chat as a
hand-off first.

## Standing rules

- **Never publish without Malcolm's clearance (his rule, Dec 1, 2026).** Nothing goes to the portfolio site, and no
  paper's `"show"` is set to `true`, until Malcolm has **reviewed the paper himself and says "cleared to publish"**
  for that paper and revision, in the chat. Only then put that day's date in `"cleared"` and set `"show": true`. A
  yes to anything else ("looks good", "go", "push it") is not clearance. A new revision needs clearing again. The
  builder refuses `"show": true` without `"cleared"`.
- When Malcolm asks a question ("why…", "what do you think?"), answer it only. Build or change nothing until he
  explicitly says go.
- **Agree on an outline with Malcolm before writing any paper.** Its status stays `outline` until he approves.
- **Proven sources only.** Every claim that isn't common knowledge is cited; every figure's caption ends with
  "Source: …"; never invent data, quotes, page numbers or references. Follow the source rules in
  `docs/PROJECT-NOTES.md`. If a source can't be found, the claim doesn't go in.
- Papers may cite earlier papers (e.g. the winglets paper) but never repeat them.
- **Before every push:** `python3 dev/papers/build_papers.py --check` and `python3 dev/check_wording.py` pass. Look at
  a paper's pages (`--preview`) before its status changes to `review` or `published`.
- **After every finished change:** commit and push to `main` with a short plain-English message, and update
  `docs/ROADMAP.md` (remove what's done), `CHANGELOG.md` and, for milestones, `docs/HISTORY.md`. A new paper also
  goes in the README's Papers table.
- **Public-ready:** no personal details anywhere (home town, school, grade, age, addresses, phone, PC or user names,
  paths, callsigns). **Always keep the credit:** `© 2026 Malcolm Syme · mcsyme11@gmail.com`.
- **Licence (Dec 1, 2026):** papers and documents CC BY-NC 4.0; material from other sources keeps its owner's terms;
  the name, the patch and the tools are not covered (`LICENSE.md`).
- **Look:** navy, brass, cream and serif type (Gelasio), the same as Malcolm's other projects. Changes to the PDF
  style (`dev/papers/paper.css`) or the patch start as a mock-up he approves.
- **Logo:** the mission patch in `brand/` (rules in `brand/README.md`). This repository is the master copy; the
  portfolio copies from here. Use the PNGs in `brand/export/`, never redraw them.
- Explain methods as a clear set of rules for which approach to use when, with examples and short, correct notes.
- Offer to do PC steps yourself, and close folder windows afterwards.
- Keep every pending to-do in `docs/ROADMAP.md`. There's no rush; Malcolm works at his own pace.

## Chats

Each chat changes only what it owns and writes work for another chat into a hand-off
(`docs/handoffs/YYYY-MM-DD - <chat> - <topic>.md`). Roadmap, change log and history are shared.

| Chat | Owns |
|---|---|
| **General/Files** | The repository: structure, `CLAUDE.md`, `README.md`, docs, the builder and its style (`dev/`), the workflow, the licence, `brand/`, `papers/_template/`, and hand-offs with the portfolio |
| **One chat per paper** (e.g. Greener Aviation) | That paper's folder in `papers/`, its section of the roadmap, and its line in the README's Papers table |

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
