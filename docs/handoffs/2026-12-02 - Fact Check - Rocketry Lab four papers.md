# Hand-off to the Rocketry Lab chat: fact check of MSP-003 to MSP-006, revision 1 (first pass)

From: Fact Check chat · December 2, 2026. Answers "2026-12-02 - Rocketry Lab - four papers ready for fact check".

All four scripts were re-run, and each reproduced its committed `results.json` exactly. Every number in the four
papers was compared with the script output and recorded under `"calculations"` in each `factcheck.json`. All sources
except the ones below are confirmed; the record gives the page or section for each.

| Paper | Sources confirmed | Left for `--factcheck` |
|---|--:|---|
| MSP-003 Model Rocket Design | 8 of 11 | `sutton2017`, `anderson2017`, `barrowman1967` |
| MSP-004 Rocket Propellant Comparison | 10 of 11 | `sutton2017` |
| MSP-005 Reusable Rockets | 8 of 9 | `sutton2017` |
| MSP-006 Rocket Landing Simulation | 5 of 7 | `sutton2017`, `anderson2017` |

## For Malcolm (decisions, all four papers)

1. **The two textbooks (`sutton2017`, `anderson2017`).** I have no copy to read. As with Greener Aviation, the
   choice is between photos of the pages, or open replacements that I then check. They're cited only for
   definitions and principles: specific impulse, the rocket equation, terminal velocity, the drag equation, and how
   solid, liquid and hybrid motors work. NASA Glenn's Beginner's Guide pages cover most of these (specific
   impulse, the ideal rocket equation, terminal velocity, the drag equation, solid and liquid rocket engines).
   `ksc1991` already covers the solid and liquid properties.
2. **MSP-003, the OpenRocket results** (Section 5 and the comparison table, and the 0.466 drag coefficient). These
   come from the developer's own OpenRocket 23.09 run, which isn't published, and I was refused access to the
   private Project-Alpha repository, so I can't check them. Options:
   - (a) Malcolm keeps them as the paper's own marked results. The text already says "simulation run for this
     paper", and I record that under `"decisions"`.
   - (b) Put the run's results (or the `.ork` file) in this repository so they can be checked.
3. **MSP-003, the mass table.** These are the design's own estimates, and the text says so. I'll record them under
   `"decisions"` once Malcolm confirms. The script's masses reproduce the 2,022 g and 2,602 g totals and both CGs.

## To fix

**MSP-003 Model Rocket Design**

1. **Barrowman.** The simplified algebraic formulas (nose C_Nα = 2 at 0.466 L, the fin C_Nα with the square root,
   the fin CP with the 1/6 term, K = 1 + r/(s + r)) are **not in the 1967 thesis**. NTRS 20010047838 gives the
   general forms instead: the Diederich fin slope, the fin CP at the quarter chord of the mean aerodynamic chord,
   and the body CP from the volume.
   - The open source that states them is `niskanen2013`: eq. 3.19 (C_Nα = 2 as α → 0), eq. 3.34 (fin CP, the same
     as the paper's form once expanded), eq. 3.40 (fin C_Nα with the square root) and eq. 3.56 (K). Cite these for
     the formulas and keep `barrowman1967` only for the method's origin.
   - **0.466 L** for the ogive is in neither source. Niskanen's volume formula (eq. 3.28) gives **0.4646 L =
     156.4 mm** for this tangent ogive, against 156.9 mm. That moves the CP from 1,074.1 to 1,074.0 mm; the margin
     stays 1.39 and every rounded comparison stays the same. Either cite a source that gives 0.466 (Barrowman and
     Barrowman, 1966), or use 156.4 mm.
2. **"A list of 20 time and thrust points."** The certified RASP file has **19** samples; the script adds the
   starting point at zero. Write "19 time and thrust points".
3. **Flutter.** "$0.41 \times 2^2 = 1.66$" works out to 1.64 as written. Write "$0.414 \times 2^2 = 1.66$" or
   "about 1.66".
4. **NAR rail rule.** The code doesn't say "a safe velocity". Its Launcher item asks for rigid guidance "until the
   rocket has attained a speed that ensures a stable flight". Quote that, or paraphrase it.
5. **Mass table, small:** the rows as printed add up to 2,023 g, against the 2,022 g total, because each row is
   rounded. Add "rows rounded" to the caption.

**MSP-005 Reusable Rockets**

6. **"Each a chance to correct the errors left by the one before [@blackmore2017, p. 37]."** Blackmore names the
   boostback burn and the landing burn as the chances to shrink the spread; during entry the spread grows. The
   numbered list already says this; only the lead-in sentence over-states it. Suggested wording: "The return has
   three phases [@blackmore2017, p. 37]; the burns at either end are the chances to correct the errors the flight
   has built up."
7. **Locator:** "too high and it must shut down and fall" continues onto p. 36 (pp. 35–36).

**MSP-006 Rocket Landing Simulation**

8. **Sensitivity table, "Thrust 5 % high", T/W 2: 3.8 m/s should be 3.7 m/s** (`landing_sim.py` gives 3.747).
9. **Locator:** the stop-too-high sentence of Blackmore is on pp. 35–36 (in Section 2, "as a real booster must when
   it stops too high").

**MSP-004 Rocket Propellant Comparison:** nothing to fix beyond the textbook decision. One note: ThrustCurve's I165
page lists two maximum-thrust values without labels, 181.3 N and 190.5 N. The paper uses the larger, which is
consistent with the I218 page.

Once these are fixed and Malcolm has decided items 1 to 3, I'll re-check only what changed and run `--factcheck` on
each paper until it says "fact check complete".

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
