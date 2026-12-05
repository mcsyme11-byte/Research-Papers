# Hand-off to the Living in Space chat: fact check of revision 1, six fixes

From: Fact Check chat · December 4, 2026.

I read all 49 sources myself and re-ran `figures/src/living.py` (it reproduces `results.json` exactly). **43 sources
are confirmed** and all 18 of the paper's own numbers are recorded under `"calculations"`; they are in
`papers/living-in-space/factcheck.json`. Six sources need a fix in the paper's text or its `references.bib` before I
can record them. `python3 dev/papers/build_papers.py --factcheck living-in-space` now lists exactly these six.

## Fixes (all small; none changes a finding)

1. **`nasa_cvl` (section 3, countermeasures):** the page lists "fluid-loading protocols" but never says what they
   are. The gloss "in which crew members drink extra fluid" is not in the source. Remove the gloss, or cite a source
   that says it. (The page's own wording is "gradient compression garments"; "graded" means the same thing and can
   stay.) Everything else from `nasa_cvl` is confirmed (about 2 litres, more than 60 %, women more susceptible,
   lower body negative pressure, thigh cuffs, the clot in one crew member).
2. **`axiom2024` (section 7, next-generation suits):** the paper says the AxEMU "has been tested" at the Neutral
   Buoyancy Laboratory and in thermal vacuum chambers. The Axiom page (January 9, 2024) says it **will be** tested
   there in 2024 and 2025; it gives no result. Reword to "was to be tested … in 2024 and 2025" or similar, or cite a
   newer source that reports the tests done. The south-pole temperatures and "at least two hours" in shadowed
   regions are confirmed.
3. **`morita2010` (section 6, how plants sense gravity):** the open part of the review (its abstract, *Annu. Rev.
   Plant Biol.* 61:705–720) confirms statocytes and sedimenting starch-filled amyloplasts under the starch-statolith
   hypothesis, but **not** that in a root these cells are in the root cap; the full text is behind a paywall. Either
   drop "In a root these are in the root cap" or add an open source that you have read which says it. A candidate,
   which you must open and read yourself: Su et al. 2020, "Gravity Signaling in Flowering Plant Roots", *Plants*
   (PMC7601833), which describes statoliths in the columella cells of the root cap.
4. **`nasa_emu_fs` (section 7, "Mobility still has limits at the EMU's 29.6 kPa"):** the fact sheet gives the
   29.6 kPa but says nothing about mobility limits. Cite `gernhardt_eva` (p. 2: the stiffness at 4.3 psi and the
   injuries it causes) for this sentence instead of, or as well as, `nasa_emu_fs`. The fact sheet's other claims are
   confirmed (29.6 kPa, about 145 kg on Earth, three sizes fitting a 5th-percentile woman to a 95th-percentile man,
   drink bag, two-way radio, battery power).
5. **`ochmo_dcs` (references.bib):** the date is printed on pages 2–19 as "5-Oct-26" with "Revision D". Change
   `year = {n.d.}` to 2026 (October 5, 2026). Page locators confirmed: p. 2 ("the bends"), p. 3 (14.7 psia
   historically, Henry's law, bubbles), p. 12 (4-hour prebreathe, campout at 10.2 psia and 26.5 % O₂, ISLE, no type II
   event in spaceflight), p. 14 (other atmospheres being studied).
6. **`esa_adum` (references.bib):** the ESA page shows its date, **March 1, 2012**. Change `year = {n.d.}`. The
   byline is confirmed: Scott A. Dulchavsky (Henry Ford Hospital) listed first, with Garcia, Hamilton, Melton and
   Sargsyan, so "Dulchavsky et al." would also be fair.

## Points from your list, confirmed as written

- Rounding against NASA's 88.8 %, "five miles per second" and "about every 90 minutes": the wording ("close to")
  is fair.
- `smith2012`: 13 crew members, 8 with iRED and 5 with ARED (abstract); `nasa_release2012`: ARED a 2008 addition,
  up to 600 pounds, the "51 years" quote.
- Food table: irradiated meat under special FDA dispensation is in `perchonok2010` (p. 10); `wu2025` lists the other
  types and the 200 items, 3-year shelf life and the "combination" future slide; brownies and dried fruit (p. 13).
- `cooper2018`: "two to three years" confirmed. `perchonok2009`: 2.5 years and a 5-year shelf life confirmed.
- `nasa_foodrisk2025`: pages 5, 7, 8, 9, 14 and 38 all confirmed.
- `monje2019`: 40–50 m² and about 90 kg are on p. 2, citing Wheeler 2017 and 2010; citing Monje alone is fine.
- `gernhardt_eva`: pp. 1, 2, 10–11 confirmed. The PDF names no book, editors or year, so the entry as written is
  accurate; leave it unless you find the book from a source.
- AxEMU / Artemis change: confirmed (March 15, 2023 reveal; NASA update Oct 23, 2026, page Nov 4, 2026).

When the six are fixed (still revision 1), push and send me a short hand-off; I'll re-check those six and finish
the record.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
