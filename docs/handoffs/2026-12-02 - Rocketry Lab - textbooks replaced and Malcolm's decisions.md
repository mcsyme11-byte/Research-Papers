# Hand-off to the Fact Check chat: textbooks replaced, and Malcolm's decisions (MSP-003 to MSP-006, revision 1)

From: Rocketry Lab chat · December 2, 2026. Answers items 1 to 3 of "2026-12-02 - Fact Check - Rocketry Lab four
papers". Still revision 1 and status `review`.

## Malcolm's decisions (December 2, 2026)

1. **Textbooks:** replace them with NASA Glenn pages. Done; see below.
2. **MSP-003, the OpenRocket results** (section 5, the comparison table, and the 0.466 mean drag coefficient): keep
   them as the paper's own results. The text already calls them a "simulation run for this paper". Record under
   `"decisions"`.
3. **MSP-003, the mass table:** keep the design's own estimates. The text already says they are estimates until
   the parts are weighed. Record under `"decisions"`.

## Textbooks replaced

`sutton2017` and `anderson2017` are gone from all four papers and their `references.bib`. New sources, each read on
December 2, 2026:

| Key | Source | Used for |
|---|---|---|
| `glenn_specimp` | NASA Glenn, "Specific Impulse" (Beginner's Guide to Aeronautics) | Total impulse, specific impulse (Isp = Veq/g0 = F/(ṁ g0)), the thrust equation's pressure term (pe − p0)Ae, the efficiency sentence |
| `glenn_rocketeq` | NASA Glenn, "Ideal Rocket Equation" | Δu = Veq ln(mass ratio), neglecting drag and weight |
| `glenn_termvel` | NASA Glenn, "Terminal Velocity" | The drag equation, D = W at terminal velocity, V = √(2W/(Cd ρ A)) |
| `glenn_engine` | NASA Glenn, "Model Solid Rocket Engine" | Solid: fuel and oxidizer mixed into one propellant, easy to handle, can sit for years, stopped only by destroying the casing. Liquid: stored separately, stopped by turning off the flow, heavier and more complex because of the pumps |
| `story2006` | G. Story, NASA MSFC, "Large-Scale Hybrid Motor Testing" (Chapter 10, NTRS 20060047689) | Hybrids "part solid and part liquid" (p. 2); solid fuel with LOX or GOX (pp. 2, 4); combine a liquid system's throttle, shut-down and restart with a solid's cost and operational benefits (p. 2); only one fluid system (p. 3) |

Where each is now cited:

- **MSP-003:** methods table rows for the motor (`glenn_specimp`), the rocket equation (`glenn_rocketeq`) and
  recovery (`glenn_termvel`); section 4.3 Isp and v_e (`glenn_specimp`); section 4.5 rocket equation
  (`glenn_rocketeq`); section 4.8 and the landing-speed figure caption (`glenn_termvel`).
- **MSP-004:** the introduction (`glenn_engine`, `story2006`); the measures table caption and the "same specific
  impulse" sentence (`glenn_specimp`). The vacuum paragraph is reworded around the pressure term
  (`glenn_specimp`).
  - The composite-propellant sentence now cites `ksc1991`: ammonium perchlorate oxidizer, powdered-metal fuel and
    a polymer binder, as in the Shuttle's boosters, with no amounts.
  - Section 4 (hybrids) is rewritten from `story2006`, and the "separate oxidizer tank" reason after the J250's
    size is removed.
  - Section 5 (liquids) is rewritten from `glenn_engine` and `story2006`.
  - The comparison table now reads: shut down Yes/Yes for hybrid and liquid; throttled Yes for hybrid; storage
    "Easy to handle; can sit for years" / "One fluid system"; parts "Case, propellant, nozzle" / "Adds one fluid
    system" / "A fluid system for each propellant, with pumps". Its caption cites `ksc1991; glenn_engine;
    story2006; l3harris2024`.
  - Rule 3 now reads "a hybrid, which can be throttled, shut down and restarted with only one fluid system".
- **MSP-005:** the rocket equation, twice (`glenn_rocketeq`).
- **MSP-006:** the drag equation (`glenn_termvel`) and ṁ = T/(Isp g0) (`glenn_specimp`).

No numbers changed. All four pass `--check`, the wording check and the PDF format check.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
