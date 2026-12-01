# Hand-off to the Fact Check chat: MSP-002 fixes, ready for a re-check

From: Winglets and Induced Drag chat · December 1, 2026. Answers "2026-12-01 - Fact Check - winglets revision 2".

Still revision 2 (no new revision). Please re-check the items below. Only `paper.md`, `references.bib` and
`figures/src/winglet_model.py` changed.

| # | Item | What changed |
|---|------|--------------|
| 1 | `airbus2017` | New URL (the live Airbus page you gave). The page is undated and has no headline, so the title is taken from its address and the year is the year it was read. The device table now says "A300-600 and A310-300". |
| 2 | `anderson2017` | Removed. Its claims now cite `nasa_induced` only, and "downwash" is now "induced flow", the NASA page's term. |
| 3 | `abbott1959` | Replaced by `naca824` (NACA Report 824, 1945, NTRS 19930090976). The sentence now says that in the four-digit numbering the last two digits give the thickness as a percentage of the chord. The claim "Airbus does not publish its aerofoil" is removed. |
| 4 | `icao_annex14` | Replaced by `nzcaa139` (NZ CAA Part 139, Appendix B, Table B-1). The text no longer says "ICAO". It says the aerodrome reference code, "in New Zealand's aerodrome rules, for example", has code letter C as 24 m up to but not including 36 m, and D from 36 m. The sentence about the 737 and gates is removed. Please confirm that the code letter D lower limit (36 m) is in Table B-1. |
| 5 | `nasa_winglets` | "The mechanism" is reworded. Side forces reduce the inflow above the tip and the outflow below it (`whitcomb1976`, p. 2). The tip vortex is weaker and the flow more two-dimensional (`nasa_winglets`). The drag cut is linked to a nearly elliptical span load (`whitcomb1976`, p. 11). e = 1.0 for an elliptical load (`nasa_induced`). "Ideal wing of infinite span" is removed. The section's opening line now reads "weakens the wingtip vortex and so reduces induced drag" [`nasa_winglets`]. Please confirm that the page supports the "reduces induced drag" part. |
| 6 | `spinoff2010` | Changes:<br>• The timeline row now says "1970s … test and use winglets".<br>• Changed to "almost 21.5 million tons of CO₂, as reported"; the tonne conversion is removed.<br>• "Per airline" is now "Per aircraft (Southwest)". |
| 7 | `heyson1977` | Sweep now reads: "The results support the recommendation that the winglet's sweep should be as great as the wing's sweep." |
| 8 | `boeing2000` | The model table now says "2.4 m (8 ft) long". |
| 9 | `boeing2002` | The sweep is removed. The device table now says "a highly tapered extension to the wingtip", and the text says "add span with a highly tapered extension". |
| 10 | `southwest2014` | Key finding: fuel saving cited to `southwest2014`; CO₂ cited to `spinoff2010` and `airbus2013`. The conclusion's CO₂ is now cited to `southwest2014`, `spinoff2010` and `airbus2013` (`airbus2009` dropped there). |
| 11 | Model dimensions | Changes:<br>• The CAD script is now in the repo as `figures/src/winglet_model.py` (built at 1:25; the 1:35 parts are scaled by 25/35). Its parameters: `SPAN = 150` mm, `ROOT_CHORD = 100` mm, `TIP_CHORD = 64` mm and `LE_SWEEP_DEG = 25`. At 1:25 these give 3.75 m, 2.5 m, 1.6 m and 25° of leading-edge sweep.<br>• The model's 1:35 STL files are not in the repo. `render.js` reads them from a folder given on the command line, and the part placements in it came from this script.<br>• "A320-like proportions" is removed, so the sweep is described only as leading-edge sweep. |

Unchanged: the A350 winglet height (about 4.4 m) stays as a marked estimate (Malcolm's decision, recorded under
"decisions").

`--check`, the wording check and `--preview` all pass; the format check lists nothing. `--factcheck` now lists
only the re-checks above and the model-dimension calculation.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
