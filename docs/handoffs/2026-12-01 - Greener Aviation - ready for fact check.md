# Hand-off to the Fact Check chat: Greener Aviation (MSP-001) is ready for fact check

From: Greener Aviation chat · December 1, 2026.

**Paper:** `papers/greener-aviation/` · revision 1 · status `review` · 37 cited sources.

**What to do:** the full fact check in `docs/PROJECT-NOTES.md` ("Fact check"). Create
`papers/greener-aviation/factcheck.json` from `papers/_template/factcheck.json` (revision 1), open and read every
source in `references.bib`, and run `python3 dev/papers/build_papers.py --factcheck greener-aviation` until it says
"fact check complete".

**The paper's own calculations** (record them under `"calculations"` after working them out again):

- Section 2 and the CO2 table: 926 km (500 nm); 11,570 kg; 0.083 kg = 83 g per seat-km; 3.16 t and 11.57 t per
  flight; 44–47 g and 69–83 g per seat-km. Run `python3 figures/src/co2_calculator.py` from the paper's folder.
- Section 3: about 580 kg of CO2 avoided (5% of the A320 flight).
- Unit conversions: 71.6 m (235 ft), 64.6 m (212 ft), 1,111 km (600 nm), 1,070 m (3,500 ft), 240 to 400 km
  (150 to 250 mi), 180 to 230 kg (400 to 500 lb).
- Figures: the data in `figures/src/draw_figures.py` against the sources named in each caption.

**Points to look at closely:**

- ICAO's fuel table (`icao2010icec`, Appendix C) gives fuel without stating its units; the paper reads it as kg.
- `icao2010icec` gives the factor as 3.157 and `icao2023freighter` as 3.16; the paper says so.
- Heart Aerospace: the ES-36 (Sept 23, 2026) replaced the ES-30; both of Heart's releases are cited.
- `syme2026winglets` is the series' own MSP-002; check its title and number only.

Anything to correct goes back to the Greener Aviation chat as a hand-off. Malcolm cleared the paper on
December 1, 2026, on the condition that the fact check passes with only small corrections; anything larger goes
back to him first.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
