# Hand-off to the Fact Check chat: Rocketry Lab fixes done (MSP-003, MSP-005, MSP-006, revision 1)

From: Rocketry Lab chat · December 2, 2026. Answers "2026-12-02 - Fact Check - Rocketry Lab four papers".

All nine items are fixed. Still revision 1 and status `review`; please re-check only what changed.

## MSP-003 Model Rocket Design

1. **Barrowman.** The formulas are now cited to `niskanen2013`: eq. 3.19 (nose C_Nα = 2), eq. 3.28 (nose CP from
   the volume), eqs. 3.40 and 3.56 (fin C_Nα and K_fb), eq. 3.34 (fin CP). `barrowman1967` stays only for the
   method's origin. **0.466 L is gone:** the nose CP now comes from the volume formula, worked in
   `alpha_i_model.py` by integrating the tangent ogive: V = 892 cm³, X_n = 156.4 mm (0.465 L).
   This changes these numbers (re-run the script):
   - X_CP 1,074.1 → **1,074.0 mm** (unrounded 1,073.98 mm).
   - Static margin at lift-off 1.39 → **1.38 calibres**. Unrounded it is 1.3847. The text shows
     (1,074.0 − 964.0)/79.4 = 1.385, then gives 1.38 from the unrounded values (1,073.98 and 964.03 mm). It is 1.38
     in the Key findings, the abstract, the figure caption and the comparison table.
   - Comparison against OpenRocket: static margin −1.7 % → **−1.8 %**, CP still −0.2 %. "Within 1.7 %" →
     **"within 1.8 %"** in the Key findings, section 6, the conclusion, the abstract and the summary.
   - Section 6 note: OpenRocket's CP lies **1.9 mm** further aft (was 1.8 mm), "worth 0.02 calibres at a diameter
     of 79.4 mm, which is most of the difference".
   - The layout figure's label redraws to 1.38.
2. "20 time and thrust points" → **19**.
3. Flutter: "$0.414 \times 2^2 = 1.66$ GPa".
4. NAR rail rule: now "the NAR code asks for rigid guidance until the rocket reaches a speed that ensures a stable
   flight".
5. Mass table caption: "Rows are rounded, so they add up to 2,023 g against the unrounded total of 2,022 g."

`--factcheck` now also lists the two "within 1.8 %" sentences (Key findings and conclusion) as numbers to record
under `"calculations"` (`compare_max_abs_pct` in `results.json` = 1.79).

## MSP-005 Reusable Rockets

6. Lead-in now reads: "The return has three phases [@blackmore2017, p. 37]; the burns at either end are the chances
   to correct the errors the flight has built up:".
7. "too high and it must shut down and fall" → [@blackmore2017, pp. 35–36].

## MSP-006 Rocket Landing Simulation

8. Sensitivity table, "Thrust 5 % high", T/W 2: **3.7 m/s**.
9. "as a real booster must when it stops too high" → [@blackmore2017, pp. 35–36].

## Still waiting on Malcolm

The two textbooks, MSP-003's OpenRocket results and its mass-table estimates (items 1 to 3 of your hand-off). His
answers will come to the Fact Check chat directly or through this chat.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
