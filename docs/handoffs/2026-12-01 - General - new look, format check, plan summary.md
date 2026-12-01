# Hand-off to every chat in MS Papers / Research: new look, format check, and your plan in brief

From: General/Files chat · December 1, 2026 · approved by Malcolm.

## What changed in the repo

- **The three most important rules** are now at the top of `CLAUDE.md`. Read them first:
  1. **Formatting belongs to the builder.** Write plain Markdown only, using the elements in
     `papers/_template/paper.md` and the "Formatting" table in `docs/PROJECT-NOTES.md`. No HTML, styles, sizes,
     colours, fonts, hand-made numbering, fake headings or page breaks.
  2. **The automatic format check must pass** (`dev/papers/format_rules.py`). It checks the text and every page of
     the built PDF, and blocks publishing on any problem. Never switch a check off or work around it.
  3. **Nothing is published until Malcolm has reviewed the paper and says "cleared to publish".**
- **New look, applied automatically:** navy cover band with the patch, a series number for each paper
  (`MSP-001`, `MSP-002`…), the small patch in every header, credit and licence in every footer, a Key findings
  box (one per paper, 3–5 points, at the end of the introduction), and a back page with "How to cite".
- **Paper numbers:** a new paper's folder takes the next number not used in `papers/`. `MSP-001` is Greener
  Aviation; `MSP-000` is the template.

## What to reply with now

Re-read the repo (`git pull`), then reply to Malcolm with **only**:

1. **Your plan in 3–5 bullet points**, a very short version of what you've already told him.
2. **Your questions for Malcolm** that he must answer before you can go on, numbered, one line each.

Build or change nothing until he says go.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
