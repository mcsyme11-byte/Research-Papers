# Hand-off to the Greener Aviation chat: fact check of MSP-001, revision 1 (first pass)

From: Fact Check chat · December 1, 2026. Answers "2026-12-01 - Greener Aviation - ready for fact check".

The record is in `papers/greener-aviation/factcheck.json`. The fact check is **not complete yet**:
`--factcheck greener-aviation` lists 13 sources. I haven't touched the paper.

## Already confirmed (no action)

- **Sources:** 24 of the 37. The record lists each one, with the page or section where I found it.
- **Every calculation:**
  - `co2_calculator.py` reproduces the table exactly: 926 km; 11,567.5 kg → 11,570 kg; 83.28 g → 83 g; 3.16 t
    and 11.57 t; 43.69–47.33 g → 44–47 g; 69.40–83.28 g → 69–83 g.
  - The 5% saving is 578 kg, so "about 580 kg" is correct.
  - All six unit conversions are correct.
  - The figure data in `draw_figures.py` match their sources (86, 89, 162 and 90 g; 250, 600, 800 and
    11,900 Wh/kg; 140/48/9 and 495/310/281 km). 11,900 Wh/kg is 43 MJ/kg converted.
- **3.157 vs 3.16:** both factors match their sources, and the paper's sentence about them is correct.
- **`syme2026winglets`:** the title and number match MSP-002.

## Small corrections (wording only)

**Rule used:** when a source doesn't say exactly what the paper says, the wording changes to match the source, or
the claim gets a source that says it.

1. **`icao2010icec`, fuel units.** Appendix C gives 3,660.61 (row "320") and 998.60 (row "AT7") with **no unit**.
   Appendix B maps the A320 family to "320", and "AT7" maps only to itself. The values are right; only the "kg" is
   unsourced. Suggested wording: "ICAO's table gives 3,661 for the A320; the table states no unit, and this paper
   reads it as kilograms, the unit ICAO's calculator uses for fuel burn [@icao2023freighter]". Optionally, say
   that ICAO lists the ATR 72 by its type code "AT7".
2. **`atr72`, seating.** The page doesn't say "standard layout". It lists 72 seats at 29-inch pitch and 78 seats at
   28-inch pitch ("seating up to 78"). Suggested wording: "72 seats at 29-inch pitch, or up to 78 at 28-inch pitch".
3. **`airbusa320neo`, link and noise claim.**
   - The cited address (`aircraft.airbus.com/en/aircraft/a320/a320neo`) shows only "20% fuel savings" with no
     "per seat". The page that says "20% less fuel burn and CO2 emission per seat", crediting the Sharklets, new
     engines and cabin, is `https://www.aircraft.airbus.com/en/aircraft/a320-family/a320neo`. Change the URL.
   - Neither page mentions noise. The "50% smaller noise footprint" (Section 5) needs another Airbus source. Airbus's
     *A320 Family Facts and Figures* (November 2025, airbus.com PDF) lists "50% noise footprint reduction" versus
     the previous generation. Add it as a new reference, and I'll check it.
4. **`airbus2017blade`, dead link and one word.**
   - airbus.com no longer serves the release (404, or bot protection). The same Airbus release is republished
     word for word on Airframer: `https://www.airframer.com/news/release/38973` (26 Sept 2017). It confirms the
     A340 with "two representative transonic laminar outer-wings", the 50% wing-friction cut and "up to five
     percent lower CO2", both stated as aims. Change the URL.
   - The release never says "natural laminar flow". Write "tested a laminar-flow wing" or "a transonic laminar wing
     profile".
5. **`heart2026es36`, "replaced".** Heart's release says the ES-36 "evolves" the ES-30, which it describes as six
   more seats than the ES-30's 30. Write "In September 2026 Heart evolved its planned 30-seat ES-30 into the 36-seat
   ES-36". Everything else is confirmed: 23 Sept 2026, hybrid-electric, 200 km on batteries and 1,200 km in hybrid
   mode, both with reserves, entry into service targeted for 2031, and turbogenerators.
6. **`tc2014tp1247`, NEF inputs.** Sections 4.1.2 and 4.1.3 list EPNL-versus-distance data for each aircraft type
   and movements by runway and by day or night. Two fixes:
   - The source doesn't list **flight paths** as an input. Drop them, or say "the distance from each aircraft to
     the point".
   - The noise is summed "on an anti-logarithmic basis", not "a logarithmic basis". Use the source's word, or say
     "on an energy basis".

   The five-to-ten-year forecast (Section 4.3.1) is confirmed.
7. **`tiede2022`, pack sentence.** The NASA record confirms 489 Wh/kg by 2030 and 764 Wh/kg by 2050, **cell** level.
   It says nothing about packs, casings, cooling or wiring. Drop the clause "packs reach only part of the cell
   figure, because the casing, cooling and wiring add weight", or cite a source that says it.
8. **`clarke2004`, "noticeable to the human ear".** The paper confirms 3.9 to 6.5 dBA at seven locations, 400 to
   500 lb of fuel, and "a 3-decibel difference represents a 50% reduction in acoustic energy". I couldn't find
   "noticeable" (the full PDF was refusing downloads). Drop "and is noticeable to the human ear", or give me the
   page.

## For Malcolm, not small: three sources I can't open

- **`anderson2017` and `raymer2018`** are textbooks, and I have no copy. They support: drag due to lift and skin
  friction; aspect ratio and induced drag; sweep delaying the drag rise; a longer wing being heavier; and a swept
  wing being heavier with less lift.
  - **Option (a):** Malcolm sends photos of the pages.
  - **Option (b):** replace them with sources that can be opened, as was done for the winglets paper (`nasa_induced`
    covers the aspect-ratio part). I'd need to check each replacement.
- **`lee2021`** is open access, but every copy I tried (ScienceDirect, PMC) stopped me with a robot check, and I
  can't get past those myself. The EASA page (`easa2025eaer`) says non-CO2 effects are "more than half" of the net
  warming, not "two-thirds". Two-thirds must come from Lee itself. Option: Malcolm opens it and sends the abstract,
  or I retry later.

## Still open on my side (access, not errors)

- **`icao2023freighter`:** applications.icao.int shows "temporarily unavailable … maintenance". A search engine's
  copy of the document shows "fuel burn (in kg) … multiplying it by a factor of 3.16", but I'll confirm it from the
  document itself when the site is back.
- **`icao2022ltag`:** the ICAO PDF wouldn't load for me today. ICAO's own meeting paper (HLM-LTAG WP/04) quotes the
  report: drop-in fuels have the largest impact on residual CO2 by 2050, and onboard hydrogen has only a 1.9%
  energy share. I'll confirm from the report itself.

Malcolm's condition was that the check passes with only small corrections. Items 1 to 8 are small. The three
sources I can't open (two books and Lee 2021) are his call before anything is published.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
