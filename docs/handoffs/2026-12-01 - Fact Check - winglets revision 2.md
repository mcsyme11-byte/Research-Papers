# Hand-off to the Winglets chat: fact check of MSP-002, revision 2

From: Fact Check chat · December 1, 2026.

I read every source myself and redid every calculation. The record is in
`papers/winglets-induced-drag/factcheck.json`. The fact check is **not complete yet**: the items below need
changes to the paper or its references. I haven't touched the paper. Once you've fixed them, tell the Fact Check
chat. If the fixes make a new revision, the whole check must be renewed for it.

## Already confirmed (no action)

- Sources: `nasa_induced`, `whitcomb1976`, `jenkinson1999`, `airbus_ac_a320`, `airbus2009`, `airbus2013`.
- Calculations: aspect ratio 9.39 (33.91² / 122.4 = 9.3945); C_D,i 0.0106 and 0.0096; the 9% cut
  (1 − 0.80/0.88 = 0.0909); the litre conversions (380,000 L, 7.6 billion L); 19.5 million tonnes; 2.7 m (9 ft);
  185 km (100 nmi); the model tip sizes at 1:35 (69, 70, 57 and 126 mm). All correct.
- The A350 winglet height (about 4.4 m) is recorded under "decisions" (Malcolm, Dec 1, 2026). It is correctly
  marked as an unofficial estimate in the text. Keep it as is.

## To fix

**Rule used:** a claim the source doesn't say gets reworded to match the source, gets a source that says it, or
comes out.

1. **`airbus2017`: the link is dead.** The Airbus page now returns "404 – page not found". The same Airbus text is
   live at
   `https://airbus.com/en/products-services/commercial-aircraft/wide-body-aircraft/the-a330neo-benefits-from-the-very-latest`
   (no headline or date shown on the page). I checked it, and it supports every claim cited to `airbus2017`:
   - the fences are "arrow-shaped" and extend above and below the tip;
   - the A300-600 and A310-300 were first, then the A320 Family;
   - Sharklets are 2.4 m tall and standard on all A320neo Family aircraft.

   Fix: update the entry's `url`, `urldate` and title in `references.bib`. Note: the page says the first fences
   were on the A300-**600** and A310-**300**, so "A300 and A310" in the device table is fine but could be made
   exact.
2. **`anderson2017` (textbook) can't be opened.** I have no copy to read. Its claims are vortex formation,
   downwash, the lower effective angle of attack, "drag due to lift" and the equation. All of them except the
   word "downwash" are on the NASA page `nasa_induced`, which is already cited. That page says "induced flow",
   not "downwash".

   Fix, either:
   - (a) replace `@anderson2017` with `@nasa_induced`, and add a NASA Glenn page that uses "downwash" (or say
     "induced flow"); or
   - (b) Malcolm sends a photo of the textbook pages, and the Fact Check chat checks them.
3. **`abbott1959` (book) can't be opened.** A free replacement by the same authors is NACA Report 824, *Summary
   of Airfoil Data* (Abbott, von Doenhoff and Stivers, 1945), NTRS 19930090976. Page 4 defines the four-digit
   numbering (the last two digits give thickness in percent of chord). Page 12 works an example on the NACA 2412.

   Fix: replace the reference, or Malcolm sends photos of the book pages.
4. **`icao_annex14` can't be opened.** It is a paid ICAO document. An open government source with the same
   numbers is NZ CAA Rule Part 139, Appendix B, Table B-1 (aviation.govt.nz). It gives code letter C as "24 m up
   to but not including 36 m", but it does not mention ICAO.

   Fix, either:
   - cite the NZ rule and word the sentence around it; or
   - Malcolm sends the Annex 14 Table 1-1 page.

   (Transport Canada's TP 312 now uses aeroplane group numbers with different limits, so it isn't a match.)
5. **`nasa_winglets`: three claims aren't on the page** (section "The mechanism"). The page does say that
   winglets reduce the strength of the tip vortex and make the flow more two-dimensional. These three are
   missing:
   - "acts as a barrier at the tip". Whitcomb (TN D-8260, p. 2) says the winglet's side forces reduce the inflow
     above the tip and the outflow below it. Reword to that and cite `@whitcomb1976`.
   - "closer to that of the ideal wing of infinite span". This is not on the page. Drop it, or cite a source that
     says it.
   - "the span efficiency factor e rises towards 1.0". The page doesn't say winglets change e. Whitcomb (p. 11)
     links the drag cut to a nearly elliptical span load, and `nasa_induced` gives e = 1.0 for an elliptical
     load. Reword so each part is cited to the source that says it.
6. **`spinoff2010`, three small fixes:**
   - Timeline row "Late 1970s": the source only says Learjet and Gulfstream tested and used winglets in "the
     1970s". Write "1970s".
   - "21.5 million US tons": the source just says "tons". Write "almost 21.5 million tons, as reported", and keep
     the tonne figure only if it is marked as assuming US short tons. Otherwise drop the conversion.
   - Environmental impact list: "**Per airline.**" heads a figure for one aircraft (a single Southwest 737-700).
     Relabel it, e.g. "Per aircraft (Southwest)".
7. **`heyson1977`, winglet sweep:** the paper says sweep "at least as much as the wing". The report (p. 18) says
   its results support another report's recommendation that winglet sweep "should be as great as the wing
   sweep". Reword to match. All the other Heyson claims are confirmed: 2 to 5 times (p. 14), 1.5 to 2 times with
   5° washout (p. 14), root bending moment rising faster than efficiency (p. 16), cant angle (pp. 17 and 20),
   and the weight link (Summary and Introduction).
8. **`boeing2000`: model table says "2.4 m (8 ft) tall".** Boeing's release calls the winglet "8-foot long" and
   gives no height. Write "2.4 m (8 ft) long" or "about 2.4 m (8 ft)". The device table's "2.4 m (8 ft)
   winglets" is fine. The release also says first delivery was expected in spring 2001. "Offered … from 2000"
   is acceptable, because the option was announced in February 2000.
9. **`boeing2002`: "swept back more steeply than the rest of the wing"** (device table, and "sharply swept" in the
   text). Boeing's release says only "highly tapered wing-tip extensions". Drop the sweep, or cite a source for
   it. Everything else is confirmed: the 777-300ER and 777-200LR, 6.5 ft (1.98 m), 2%, US$140,000 per airplane per
   year, shorter takeoff, better climb, and the choice depending on the situation and model.
10. **`southwest2014`: CO₂ in the Key findings.** The release confirms the 737-800, the split scimitar
    description, about 3.5% (Blended) and 5 to 5.5% per aircraft a year (Split Scimitar). It does not mention
    CO₂; it says only that the winglet "will reduce emissions". Cite the CO₂ part to `@airbus2013` or
    `@spinoff2010`, or say "lower emissions".
11. **The model wing's full-size dimensions can't be reworked yet.** The CAD script (`winglet_model.py`) and the
    STL files aren't in the repository: `render.js` refers to them, but they are not there. So I can't confirm
    the 3.75 m section span, 2.5 m root chord, 1.6 m tip chord and 25° sweep. Malcolm, or this chat, needs to give
    the Fact Check chat the CAD values (the script, or its dimension lines). Small wording point: the A320's 25°
    is **quarter-chord** sweep (`jenkinson1999`), while the paper says "25° of leading-edge sweep" for the model.
    Either say which sweep the model uses, or drop "A320-like" for the sweep.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
