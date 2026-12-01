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

## The four most important rules (every chat, every time)

1. **Formatting belongs to the builder, never to a paper (Malcolm's rule, Dec 1, 2026).** Every paper gets the
   same professional look automatically from `dev/papers/paper.css` and `build_papers.py`: the navy cover band
   with the patch, the paper number, the small patch and series name in every header, the credit and licence in
   every footer, numbered sections, figures and tables, the Key findings box and the back page. A paper's chat
   writes **plain Markdown only**, using just the elements in `papers/_template/paper.md` and the rules in
   `docs/PROJECT-NOTES.md` ("Formatting"): no HTML, no styles, sizes, colours or fonts, no hand-made numbering,
   no fake headings, no page breaks. Only the General/Files chat changes the look, and only after Malcolm
   approves a mock-up.
2. **The automatic format check must pass (Malcolm's rule, Dec 1, 2026).** `dev/papers/format_rules.py` checks the
   text on every `--check` and every built PDF on every push (page size, fonts, header and footer on every page,
   cover, number, back page, nothing past the margins, no DRAFT, figure sharpness, table captions, the Key
   findings box). Any problem on a published paper stops publishing. Never switch a check off or work around it
   to get a paper through; fix the paper, or bring the problem to the General/Files chat.
3. **Every fact is checked against its source before publishing (Malcolm's rule, Dec 1, 2026).** When a draft is
   finished its status becomes `review`, and the **Fact Check chat** (a fresh check that didn't write the paper)
   opens and reads every source itself, never from memory, and records the result in the
   paper's `factcheck.json`: for each source, where in it the claims were found, what they support, and
   "confirmed" or "corrected". Every number in the text is cited in its sentence (or the cited sentence just
   before) or recorded as the paper's own calculation and worked out again. A claim that can't be confirmed comes
   out, unless Malcolm decides to keep it as a marked estimate (recorded under `"decisions"`). A new revision needs a new fact check. `dev/papers/fact_rules.py` blocks publishing until the record is
   complete and matches the paper; `python3 dev/papers/build_papers.py --factcheck <folder>` lists what's left.
   The full rule is in `docs/PROJECT-NOTES.md` ("Fact check").
4. **Never publish without Malcolm's clearance (his rule, Dec 1, 2026).** See the first standing rule below.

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
- **Before every push:** `python3 dev/papers/build_papers.py --check` and `python3 dev/check_wording.py` pass. Before
  a paper's status changes to `review` or `published`, build it with `--preview`, read the format check's result
  (it must list nothing) and look at every page. Before it changes to `published`, `--factcheck <folder>` must
  say "fact check complete"; only then does it go to Malcolm for his review and clearance.
- **Paper numbers:** each paper has a series number, `MSP-001`, `MSP-002`…, taken when its folder is made: the next
  number not used in `papers/`. It never changes and is never reused. `MSP-000` is the template.
- **After every finished change:** commit and push to `main` with a short plain-English message, and update
  `docs/ROADMAP.md` (remove what's done), `CHANGELOG.md` and, for milestones, `docs/HISTORY.md`.
- **The README's Papers table writes itself:** after changing any `paper.json` (a new paper, a new status, a
  title) or `docs/planned-papers.json`, run `python3 dev/update_readme.py` and commit README.md with the change.
  Never edit the table by hand; `--check` fails when it's out of date. A paper that's agreed but has no folder
  yet goes in `docs/planned-papers.json`; when its folder is made, its entry there is removed.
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
- **Paste-ready hand-offs (Malcolm's rule, Dec 1, 2026):** whenever a chat hands work to the Fact Check chat, or the
  Fact Check chat hands work back, it also gives Malcolm a brief hand-off in the chat, in one code block, ready to
  copy and paste into the other chat (what to pull and read, what to do, and where the full hand-off file is).
- Keep every pending to-do in `docs/ROADMAP.md`. There's no rush; Malcolm works at his own pace.

## Chats

Each chat changes only what it owns and writes work for another chat into a hand-off
(`docs/handoffs/YYYY-MM-DD - <chat> - <topic>.md`). Roadmap, change log and history are shared.

| Chat | Owns |
|---|---|
| **General/Files** | The repository: structure, `CLAUDE.md`, `README.md`, docs, the builder and its style (`dev/`), the workflow, the licence, `brand/`, `papers/_template/`, and hand-offs with the portfolio |
| **One chat per paper** (e.g. Greener Aviation) | That paper's folder in `papers/` (except `factcheck.json`), its section of the roadmap, and its own entries in `docs/planned-papers.json` |
| **Fact Check** | Each paper's `factcheck.json`, and nothing else. Checks only papers in `review`; reads every cited source itself; runs `build_papers.py --factcheck <folder>` until it says "fact check complete". Never edits a paper's text and never sets `"show"`, `"cleared"` or `"published"`; anything to correct goes to that paper's chat as a hand-off |

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
