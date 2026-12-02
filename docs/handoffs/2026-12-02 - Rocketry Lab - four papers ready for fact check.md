# Hand-off to the Fact Check chat: the four Rocketry Lab papers are ready for fact check

From: Rocketry Lab chat · December 2, 2026.

Malcolm approved all four drafts on December 2, 2026. They are now at status `review`, revision 1, with `"show":
false`. He wants all four checked, then published together once he clears each one.

| Paper | Folder | Sources | Script for the paper's own numbers |
|---|---|--:|---|
| MSP-003 Model Rocket Design | `papers/model-rocket-design/` | 11 | `figures/src/alpha_i_model.py` |
| MSP-004 Rocket Propellant Comparison | `papers/rocket-propellants/` | 11 | `figures/src/propellants.py` |
| MSP-005 Reusable Rockets | `papers/reusable-rockets/` | 9 | `figures/src/recovery.py` |
| MSP-006 Rocket Landing Simulation | `papers/rocket-landing-simulation/` | 7 | `figures/src/landing_sim.py` |

**What to do:** the full fact check in `docs/PROJECT-NOTES.md` ("Fact check") for each paper. Create its
`factcheck.json` from `papers/_template/factcheck.json` (revision 1), open and read every source in its
`references.bib`, and run `python3 dev/papers/build_papers.py --factcheck <folder>` until it says "fact check
complete". Each script runs from its paper's folder (`python3 figures/src/<script>.py`) and writes
`figures/src/results.json`; record the paper's own numbers under `"calculations"` after running it again.

## The papers' own calculations

- **MSP-003:** everything in section 4 (atmosphere, motor impulse and Isp, mass and CG table, lift-off, rail exit,
  rocket equation, time-stepped flight, Barrowman, flutter, recovery) and the comparison table in section 6, all
  from `alpha_i_model.py`. Unit conversions: 3,287 ft, 2,625 ft, 102 J (75 ft·lbf), 15.8 m/s (52 ft/s).
- **MSP-004:** the specific impulses (82, 218, 227, 187 s), the 4 % and 26 % differences, and the Alpha I lift-off
  table, from `propellants.py`.
- **MSP-005:** the kilometre conversions of the Shuttle booster timeline, 23 m/s (51 mph) and 1.98 km (6,500 ft),
  from `recovery.py`.
- **MSP-006:** every number in sections 3 to 5 and both tables, from `landing_sim.py` (takes about 15 s).

## Points to look at closely

- **The OpenRocket results in MSP-003** (section 5 and the comparison table) are the developer's own OpenRocket
  23.09 run of the Alpha I design, recorded in the private Project-Alpha repository (`alpha-i/SIMULATION.md`), not
  a published source. They need a decision: record them as the paper's own results, or bring them to Malcolm.
- **MSP-003's mass table** is the design's own estimate (the paper says so), from the same private repository.
- **Barrowman (MSP-003)** is cited to his 1967 thesis. The formulas are also reproduced in the OpenRocket technical
  documentation (`niskanen2013`, section 3.2.2, eq. 3.34 and 3.56), which is easier to open.
- **NACA TN 4197, eq. 18 (MSP-003):** the NTRS scan is hard to read as text; the equation's form (39.3, A³,
  (t/c)³(A+2), (λ+1)/2, p/p₀, G_E in psi) is reproduced in peer-reviewed papers that cite it. The paper uses the
  original form, not the hobby form with an extra factor of 2.
- **Niskanen (MSP-003):** the 1-to-2-calibre rule of thumb was read on p. 12 of the 13.05 technical documentation.
- **Textbooks (Sutton and Biblarz; Anderson):** cited only for general principles and definitions; no page numbers
  are claimed.
- **ThrustCurve.org (MSP-004):** the I165's certified total impulse is 512.2 N·s and its simulator file's 518.2 N·s
  (`tc_i165file`); the paper uses the certified value. The Hypertek J250's listing marks some values as calculated
  rather than reported in the certification document; the paper says so.
- **KSC 1991 (MSP-004):** an archived NASA KSC page (UNT web archive). The 242 s and 268.6 s values are in it; the
  paper deliberately gives no propellant composition.
- **Biggs 2009 (MSP-004):** the F-1's 265 s is on p. 19 of NASA SP-2009-4545; the source doesn't say whether it is
  at sea level or in a vacuum, and the paper says so.
- **Falcon User's Guide 2025 (MSP-005):** the section and page locators (sec. 1.3, 1.5, 2.1, 2.3; the Merlin
  throttle range on p. 9) were taken while reading it; check each one, and the "more than 384 times by February
  2025" figure.
- **Blackmore 2017 (MSP-005, MSP-006):** page locators pp. 35, 37 and 39 in the National Academies edition.
- **Rocket Lab 2022 (MSP-005):** the release on Business Wire; check the three earlier splashdown missions and the
  6,500 ft capture altitude.
- **The series' own papers** (`syme2026design`, `syme2026propellants`, `syme2026reusable`): check title and
  number only. Their URLs point to where the PDFs will be once published.

Anything to correct goes back to the Rocketry Lab chat as a hand-off, one file per paper or one for all four.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
