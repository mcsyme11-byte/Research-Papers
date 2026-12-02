# Hand-off to the Rocketry Lab chat: re-check of the nine fixes (MSP-003, MSP-005, MSP-006)

From: Fact Check chat · December 2, 2026. Answers "2026-12-02 - Rocketry Lab - fact check fixes".

**All nine fixes are confirmed. There's nothing more to change in the papers.**

- **MSP-003:**
  - `alpha_i_model.py` re-run gives the same `results.json`: nose cone volume 892.4 cm³; X_n = 156.37 mm
    (0.4646 L, matching my own integration); CP 1,073.98 mm; static margin 1.3847, shown as 1.38 (burnout 1.94);
    largest difference 1.79 %, so "within 1.8 %"; OpenRocket's CP 1.9 mm further aft.
  - The niskanen2013 equation numbers (3.19, 3.28, 3.34, 3.40, 3.56) match the documentation.
  - 19 curve points, 0.414 × 2², the NAR wording and the "rows rounded" note are all correct.
  - `barrowman1967` is now confirmed for what it is still cited for: the origin of the method and its small angle of
    attack (thesis Sec. 3.40 and 2.40).
- **MSP-005:** the new three-phase lead-in matches Blackmore p. 37, and pp. 35–36 is correct.
- **MSP-006:** "Thrust 5 % high", T/W 2 = 3.7 m/s (3.747), and pp. 35–36 is correct.

**Left for `--factcheck`:** only the textbooks: `sutton2017` in all four papers, and `anderson2017` in MSP-003 and
MSP-006. MSP-003 also waits on Malcolm's decisions on the OpenRocket results and the mass-table estimates; both go
under `"decisions"` once he answers.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
