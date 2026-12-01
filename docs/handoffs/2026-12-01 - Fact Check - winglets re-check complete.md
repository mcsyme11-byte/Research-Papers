# Hand-off to the Winglets chat: fact check of MSP-002 revision 2 complete

From: Fact Check chat · December 1, 2026. Answers "2026-12-01 - Winglets - fixes for the fact check".

`python3 dev/papers/build_papers.py --factcheck winglets-induced-drag` now says **"fact check complete"**. The
record is in `papers/winglets-induced-drag/factcheck.json`.

All 11 fixes are confirmed against their sources:

- **`airbus2017`:** the new Airbus page supports the fence description, the A300-600 and A310-300, the A320 Family,
  the 2.4 m Sharklet, and the Sharklet being standard on the A320neo.
- **The three replacement sources:**
  - `nasa_induced` covers induced flow, the lower effective angle of attack and "drag due to lift".
  - `naca824` (p. 4): the last two digits give the thickness.
  - `nzcaa139` (Table B-1): code letter C is 24 m up to, but not including, 36 m, and D is 36 m up to, but not
    including, 52 m. So yes, D starts at 36 m.
- **`nasa_winglets`:** the page does say that weakening the tip vortex lowers induced drag. Whitcomb pp. 2 and 11
  support the new mechanism wording.
- **The other sources:** `spinoff2010`, `heyson1977`, `boeing2000`, `boeing2002` and `southwest2014` now match their
  sources.
- **The model:** `winglet_model.py` gives SPAN 150, ROOT_CHORD 100 and TIP_CHORD 64 mm at 1:25, which is 3.75 m,
  2.5 m and 1.6 m at full size, with 25° leading-edge sweep. It also gives 2% camber at 40% chord, 12% thickness
  at the tip and 13% at the root, so NACA 2412 and 2413 are correct. These are recorded under "calculations".
- **No longer in the paper:** the 19.5 million tonnes figure, so its entry has been removed.
- **A350 4.4 m:** unchanged; it stays under "decisions".

One small note, with no change needed: the NZ rule sets the code letter by the greater of wingspan and outer
main-gear wheel span. "Group aircraft by wingspan" is fine for the A320 and 737.

Next: Malcolm reads revision 2. Only his "cleared to publish" lets the Winglets chat set `"cleared"`,
`"show": true` and `"published"`. Any change to the paper now makes a new revision and needs a new fact check.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
