# Roadmap

Every pending to-do, per part of the project. Remove an item when it's done (it goes in `CHANGELOG.md`). No rush.

## Repository (General/Files chat)

- [ ] Portfolio: its chat makes the Studies page read the published list (hand-off of Dec 1, 2026), and copies the
      patch from `brand/` from now on.
- [ ] Once Malcolm clears the winglets paper (MSP-002) to publish: hand-off to the portfolio chat to replace the
      Studies page's own copy (`assets/studies/winglets/`, the 28 October version) with the published list's entry.
- [ ] Later, if wanted: a Project Record PDF of the whole repository, like MS 3D Printing's.

## Greener Aviation (`papers/greener-aviation/`, MSP-001)

- [ ] Fact Check chat: check every source and the paper's own numbers, and fill in `factcheck.json` (status
      `review`). The paper's own calculations to work out again: the CO2 table and the 580 kg and 11,570 kg figures
      in Section 2 (`figures/src/co2_calculator.py`), the unit conversions, and the data in the three figures
      (`figures/src/draw_figures.py`).
- [ ] Greener Aviation chat: fix anything the fact check sends back.
- [ ] Publish when `--factcheck greener-aviation` says "fact check complete". Malcolm cleared it on Dec 1, 2026 on
      the condition that the fact check passes with only small corrections; anything larger goes back to him first.

## Winglets and Induced Drag (`papers/winglets-induced-drag/`, MSP-002)

Moved into this repository on Dec 1, 2026 (Malcolm's decision), as revision 2 of the 23 November version.

- [ ] Fact check, first pass done Dec 1, 2026: 6 sources and every worked number confirmed; the A350 height is
      recorded as Malcolm's decision. Winglets chat: fix the 11 items in the hand-off
      `docs/handoffs/2026-12-01 - Fact Check - winglets revision 2.md` (a dead Airbus link, three sources that
      can't be opened, wording that goes beyond its source). Malcolm: send the model's CAD dimensions so the
      model wing's full-size figures can be checked.
- [ ] Fact Check chat: re-check the fixed items, then run `--factcheck winglets-induced-drag` until complete.
- [ ] Decide whether to link the model's CAD files (`related` in `paper.json`); they would need a public home first.
- [ ] Malcolm says "cleared to publish" for revision 2; then `published`, `show: true` and that day's date in
      `cleared`.

## Rocketry Lab (one chat, four papers, one at a time)

Malcolm's plan (Dec 1, 2026): write all four drafts, then one large fact check of all four at the end (with the new
fact-check system he is setting up), then publish all four together once he clears each one.

- [ ] All four drafts are written (Dec 1, 2026). Next: Malcolm reads them; then status `review` and the fact check of
      all four with the new fact-check system Malcolm is setting up.
- [ ] Later options: fin flutter, weathercocking in a crosswind, cold-weather motor performance.

### Model Rocket Design (`papers/model-rocket-design/`, MSP-003)

Outline approved by Malcolm on Dec 1, 2026; first draft written the same day (status `draft`, not public).

- [ ] Malcolm reads the first draft and gives his changes.
- [ ] Fin flutter: no published shear modulus for G10 laminate was found, so the paper gives the smallest modulus
      that keeps the fins below the NACA TN 4197 boundary (0.41 GPa; 1.66 GPa for a factor of two on speed).
      Add a sourced or measured value if one turns up.
- [ ] For Project Alpha (Malcolm to pass on to its Math/Science/Theory chat; this chat never changes that repo):
      its fin flutter check uses a hobby form of NACA TN 4197 with an extra factor of 2, which makes the flutter
      speed √2 too high (618 m/s; with TN 4197 eq. 18 and its 3.0 GPa it is 437 m/s, still 2.7 times the top speed),
      and its 3.0 GPa for G10 has no source. Its "within 4 %" agreement is in fact within 1.7 %.
- [ ] Malcolm says "cleared to publish" for revision 1; then `published`, `show: true` and that day's date in
      `cleared`.
- [ ] Later revision: add Alpha I's flight data (apogee and drag from the altimeter, the parachute drop test).

### Rocket Propellant Comparison (`papers/rocket-propellants/`, MSP-004)

Outline approved by Malcolm on Dec 1, 2026; first draft written the same day (status `draft`, not public).

- [ ] Malcolm reads the first draft and gives his changes.
- [ ] The Hypertek J250's specific impulse rests on ThrustCurve.org values that the site marks partly as calculated;
      look for the TRA certification document itself.
- [ ] The F-1's 265 s has no stated condition (sea level or vacuum) in its source; look for a NASA source that
      states it.
- [ ] Malcolm says "cleared to publish" for revision 1.

### Reusable Rockets (`papers/reusable-rockets/`, MSP-005)

Outline approved by Malcolm on Dec 1, 2026; first draft written the same day (status `draft`, not public).

- [ ] Malcolm reads the first draft and gives his changes.
- [ ] No published touchdown speed was found for Electron's first stage, and no official Falcon 9 stage-separation
      speed or altitude; the paper leaves both out. Add them if an original source turns up.
- [ ] Malcolm says "cleared to publish" for revision 1.

### Rocket Landing Simulation (`papers/rocket-landing-simulation/`, MSP-006)

Outline approved by Malcolm on Dec 1, 2026; first draft written the same day (status `draft`, not public).

- [ ] Malcolm reads the first draft and gives his changes.
- [ ] The landing motor is an idealized model input (constant thrust, specific impulse of the I218), as the paper
      says; the model's own numbers go in `"calculations"` at the fact check (run `figures/src/landing_sim.py`).
- [ ] Malcolm says "cleared to publish" for revision 1.

## Ideas for later papers

- Living in Space (likely next).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
