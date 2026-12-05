# Change log

## 2026-12-04

- **Living in Space (MSP-007), revision 1, published:** fact check complete (50 sources, 18 calculations), cleared
  by Malcolm on Dec 4, 2026. Links to its own Studies page.
- Living in Space (MSP-007): the first publish run stopped on a font warning (the subscript characters in "log₁₀"
  aren't in Gelasio, so a fallback font was used); now written as Markdown subscript (`log~10~`). Same words and
  revision; the check now finds only Gelasio.
- Living in Space (MSP-007): fact check complete for revision 1 (50 sources, including the new `su2020`; all six
  fixes confirmed). Ready for Malcolm's review.
- Living in Space (MSP-007): the Fact Check chat's six fixes (43 of 49 sources and all calculations confirmed):
  fluid-loading gloss removed, AxEMU tests reworded as planned, root-cap claim now cited to a new open source (Su et al.
  2020), mobility sentence also cited to Gernhardt, dates added for OCHMO-TB-037 and the ESA ultrasound page. Back to
  the Fact Check chat for the re-check.
- Living in Space (MSP-007): fact check of revision 1 recorded in `factcheck.json` (43 of 49 sources and all 18
  calculations confirmed); six small fixes handed to the Living in Space chat
  (`docs/handoffs/2026-12-04 - Fact Check - Living in Space revision 1.md`).
- Living in Space (MSP-007): draft approved by Malcolm; status `review`; hand-off to the Fact Check chat
  (`docs/handoffs/2026-12-04 - Living in Space - ready for fact check.md`).
- **Living in Space (MSP-007) started:** question and outline approved by Malcolm (Dec 4, 2026); revision 1 drafted
  in `papers/living-in-space/` (status `draft`): weightlessness and the ways of making it, the body in microgravity,
  health monitoring, food, plants and spacesuits, with 49 NASA, CSA, ESA, Axiom Space and peer-reviewed sources,
  six tables, four figures drawn for the paper (`figures/src/living.py`) and a rule set in each section. Malcolm
  asked for a longer, more detailed paper than the others (about 7,800 words, 28 pages).

## 2026-12-03

- Publish the four Rocketry Lab papers together (revision 1, fact check complete, cleared by Malcolm): MSP-003 Model
  Rocket Design, MSP-004 Rocket Propellant Comparison, MSP-005 Reusable Rockets and MSP-006 Rocket Landing
  Simulation. Each links to its own Studies page.
- Rocketry Lab: fact check complete for all four papers (MSP-003 to MSP-006); MSP-004's three wording fixes
  confirmed. Ready for Malcolm's review.
- **Winglets and Induced Drag (MSP-002), revision 3, published:** the Studies link in "related" now points at the
  paper's own portfolio page; text unchanged. Fact check complete (on the branch `winglets-rev3`), cleared by Malcolm
  on Dec 3, 2026.
- Publish Greener Aviation revision 2: link to its own Studies page and CO₂ in the summary; fact check complete,
  cleared by Malcolm.
- Rocket Propellant Comparison (MSP-004): the three fact-check wording fixes (specific impulse as thrust per unit
  weight flow; Story locator pp. 3, 14; the composite-propellant sentence now about the Shuttle's boosters). Back to
  the Fact Check chat.

## 2026-12-02

- Rocketry Lab: fact check complete for MSP-003, MSP-005 and MSP-006 (NASA Glenn sources confirmed; Malcolm's
  OpenRocket and mass-table decisions recorded). MSP-004 has three small wording fixes left.
- Portfolio confirmed (its commit c1fa662): Studies index with search and Download PDF, and a page for every
  paper (`studies/paper/?paper=<folder-name>`). Template's related link now points there.
- Rocketry Lab: the two textbooks replaced with NASA sources Malcolm chose (four NASA Glenn Beginner's Guide pages
  and a NASA MSFC report on hybrid motors); MSP-004's hybrid and liquid sections and comparison table rewritten
  from them. Malcolm's decisions recorded for the Fact Check chat: MSP-003 keeps its OpenRocket results as its own
  and its estimated mass table.

- Rocketry Lab: fact-check re-check. All nine fixes confirmed (MSP-003's new nose-cone CP 156.4 mm, margin
  1.38, agreement within 1.8 %); only the textbooks and Malcolm's MSP-003 decisions are left.

- Rocketry Lab: the nine fact-check fixes. MSP-003's Barrowman formulas now cited to the OpenRocket technical
  documentation, with the nose cone's centre of pressure from its volume (156.4 mm; static margin 1.38, agreement
  within 1.8 %), 19 curve points, the NAR rail wording and a rounding note; MSP-005's three-phase lead-in and
  locators; MSP-006's 3.7 m/s and locator. Back to the Fact Check chat.

- Rocketry Lab (MSP-003 to MSP-006): first fact check. All four scripts reproduce their results; every
  calculation and 31 of 38 sources confirmed; the open items are in a hand-off to the Rocketry Lab chat.
- Publish Greener Aviation (MSP-001, revision 1): fact check complete (40 sources), cleared by Malcolm.
- Greener Aviation (MSP-001): fact check of revision 1 complete. All 40 sources confirmed, every calculation
  and figure redone, Malcolm's kilograms decision recorded; only small wording corrections were needed.
- Greener Aviation: two last fact-check wording fixes (LTAG "international aviation", CORSIA clause).
- Greener Aviation (MSP-001): the LTAG report and the Canadian Aviation Regulations checked; Malcolm's
  kilograms decision recorded. Two one-phrase fixes left before the fact check is complete.
- Greener Aviation: the 3.16 factor now cites the Canadian Aviation Regulations (ICAO's applications site is
  down), and reading ICAO's fuel table as kilograms is marked as the paper's own assumption (Malcolm's decision).
- Greener Aviation (MSP-001): fact-check re-check. The 8 fixes, the new Airbus source and the five NASA/NACA
  replacement sources all confirmed: 38 of 40 sources. Two ICAO documents are still to be opened.
- Greener Aviation: the two textbooks replaced by open NASA and NACA sources, and Lee et al. 2021 voided (its
  claim now follows EASA: non-CO2 effects are "more than half" of aviation's net warming), both by Malcolm's decision.
- Rocketry Lab: Malcolm approved the four drafts (MSP-003 to MSP-006); all four set to `review` and handed to the
  Fact Check chat (`docs/handoffs/2026-12-02 - Rocketry Lab - four papers ready for fact check.md`).

- Portfolio confirmed (its commit 0cdb3b7): the Studies page reads the published list; the Winglets paper (MSP-002,
  revision 2) is shown from it; `brand/` here is the patch's master copy. The list's format stays as is; any change
  goes to the portfolio chat as a hand-off first.

- Greener Aviation: the 8 small fact-check fixes (ICAO fuel units, ATR seating, Airbus links and a new Airbus
  source for the A320neo noise claim, BLADE wording, Heart ES-36 "evolves", NEF inputs, NASA cell figures, Clarke).

## 2026-12-01

- Winglets and Induced Drag: the 1:35 model's CAD files (STEP and STL, and one zip) added in
  `papers/winglets-induced-drag/model/`, and linked from the paper's "related" list so the Studies page can show them.
- Greener Aviation (MSP-001): first fact check of revision 1. 24 of 37 sources and every calculation and figure
  confirmed; eight small wording fixes, two textbooks and one article to settle, and two ICAO documents to re-open
  are listed in a hand-off. Not complete yet.
- **Winglets and Induced Drag (MSP-002), revision 2, published:** fact check complete, cleared by Malcolm on
  Dec 1, 2026. It is the first paper in the published list. The first Publish run stopped on the format check: the
  subscript character in "CO₂" isn't in Gelasio, so the text now writes it as a Markdown subscript (same words).
- Winglets and Induced Drag (MSP-002): fact check of revision 2 complete. All 15 cited sources confirmed (three
  replaced with sources that can be opened), every worked number redone, including the model's dimensions from
  `winglet_model.py`; the A350 height kept as Malcolm's marked estimate. Ready for Malcolm's review.
- Winglets and Induced Drag (MSP-002): the 11 fact-check items fixed. The textbook, NACA book and ICAO references
  are replaced with open sources (NASA Glenn, NACA Report 824 and NZ CAA Part 139). Claims are reworded to match
  their sources, a dead Airbus link is updated, and the CAD script is added for the model's dimensions. Back to
  the Fact Check chat for a re-check.
- Rocket Landing Simulation (Rocketry Lab) started as MSP-006: outline approved by Malcolm, first draft written
  (status `draft`, not public). A one-dimensional model (`figures/src/landing_sim.py`) lands the Alpha I design
  under parachutes and on an idealized landing motor, with a timing-error study; two figures. All four Rocketry Lab
  drafts are now written.
- Winglets and Induced Drag (MSP-002): first fact check of revision 2. Six sources and every worked number
  confirmed; the A350 winglet height recorded as Malcolm's decision; eleven items handed to the Winglets chat
  (`factcheck.json` and a hand-off). Not complete yet.
- Reusable Rockets (Rocketry Lab) started as MSP-005: outline approved by Malcolm, first draft written (status
  `draft`, not public). Parachute recovery (hobby dual-deploy, the Shuttle's boosters), Falcon 9 propulsive recovery
  and Electron's helicopter catch compared; ten sources from NASA, SpaceX, Rocket Lab and the National Academies;
  two figures drawn by `figures/src/recovery.py`.
- Rule: hand-offs to and from the Fact Check chat also come as a brief paste-ready block for Malcolm.
- Rocket Propellant Comparison (Rocketry Lab) started as MSP-004: outline approved by Malcolm, first draft written
  (status `draft`, not public). Black powder, two composite reloads for the same case (I218 and I165), a certified
  hybrid, and the Shuttle booster, F-1 and RS-25 compared by specific impulse; eleven sources; one figure drawn by
  `figures/src/propellants.py`.
- Greener Aviation goes to review: abstract and summary written, every sourced number cited in its own
  sentence, and the Alice program-pause sentence (trade press only) removed.
- Fact Check chat added (owns only `factcheck.json`); `"decisions"` in the fact-check record for claims Malcolm
  keeps as marked estimates.
- Winglets and Induced Drag (MSP-002): Malcolm read the draft; status now `review`. Every sourced number is now
  cited in its own sentence, ready for the fact check.
- Fact-check rule and gate: every source checked against the source itself by a fresh check, recorded in each
  paper's `factcheck.json`; every number cited or recorded as a worked calculation; `dev/papers/fact_rules.py`
  blocks publishing until complete; `--factcheck <folder>` lists what's left.
- Greener Aviation (MSP-001): outline agreed; first draft written (status `draft`) with 38 checked
  sources, two tables, three figures drawn from public data and the CO2 calculator script.
- Model Rocket Design (Rocketry Lab) started as MSP-003: outline approved by Malcolm, first draft written (status
  `draft`, not public). Alpha I worked by hand from first principles and compared with OpenRocket 23.09 (all eight
  results within 1.7 %); eleven checked sources; four figures drawn from the data by
  `figures/src/alpha_i_model.py`, which also reproduces every number in the paper.
- Winglets and Induced Drag moved into the repository as MSP-002, revision 2 (first draft, not public): the
  23 November text rewritten as plain Markdown in the third person, with IEEE references to original sources only
  (news and blog sources replaced or removed), a Key findings box, and the 1:35 model section shortened. Its two
  model figures are drawn from the model's print files by `figures/src/render.js` and `compose.py`.
- README's Papers table now written automatically from the papers (`dev/update_readme.py`), with the four
  planned Rocketry Lab papers; `--check` fails when it's out of date.
- New paper look (approved by Malcolm): navy cover band, series number (MSP-001…), small patch and series name in
  every header, licence in every footer, Key findings box, back page with "How to cite this paper".
- Automatic format check (`dev/papers/format_rules.py`) on the text and on every built PDF; it blocks publishing.
- Formatting rule and format check made the most important rules in `CLAUDE.md`.
- Publishing rule: a paper goes public only after Malcolm reviews it and says "cleared to publish"; the date
  goes in `"cleared"`, and the builder refuses `"show": true` without it.
- Repository set up: README, CLAUDE.md, licence (CC BY-NC 4.0; name, patch and tools excluded), project notes,
  roadmap, history and Claude project setup.
- Mission patch adopted from the portfolio site (commit 6937d48); `brand/` is now its master copy.
- Paper builder (`dev/papers/`): checks every paper, builds the PDF (Gelasio, IEEE citations, numbered sections,
  figures and tables, equations), draws every page and writes the published list.
- Publish workflow: wording check, paper check and build on every push to main; published papers go to GitHub Pages;
  drafts kept as a download.
- Paper template (`papers/_template/`) and the Greener Aviation folder (outline).
- First Publish run passed; the published list is live (empty until the first paper is published).
- Hand-off to the portfolio chat: read the published list on the Studies page; copy the patch from here.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
