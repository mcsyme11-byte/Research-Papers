# Roadmap

Every pending to-do, per part of the project. Remove an item when it's done (it goes in `CHANGELOG.md`). No rush.

## Repository (General/Files chat)

- [ ] Portfolio: its chat makes the Studies page read the published list (hand-off of Dec 1, 2026), and copies the
      patch from `brand/` from now on.
- [ ] Once Malcolm clears the winglets paper (MSP-002) to publish: hand-off to the portfolio chat to replace the
      Studies page's own copy (`assets/studies/winglets/`, the 28 October version) with the published list's entry.
- [ ] Later, if wanted: a Project Record PDF of the whole repository, like MS 3D Printing's.

## Greener Aviation (`papers/greener-aviation/`)

- [ ] Agree the outline with Malcolm (scope: wing efficiency, electric and hybrid aircraft, emissions per flight,
      airport noise; may cite the winglets paper, not repeat it).
- [ ] Gather sources into `references.bib`; check each one.
- [ ] Write the sections (status `draft`); draw the figures from public data.
- [ ] Check every claim against its source (status `review`).
- [ ] Write the abstract and summary last; publish (`published`, `show: true`).

## Winglets and Induced Drag (`papers/winglets-induced-drag/`, MSP-002)

Moved into this repository on Dec 1, 2026 (Malcolm's decision), as revision 2 of the 23 November version.

- [ ] Malcolm reads the first draft (status `draft`) and gives his changes.
- [ ] A350 winglet height (about 4.4 m) has no published source: Airbus does not give it. Malcolm chose to keep it
      as a marked estimate; look again for an Airbus or other original source before `review`.
- [ ] Decide whether to link the model's CAD files (`related` in `paper.json`); they would need a public home first.
- [ ] Check every claim against its source again (status `review`); look at every page with `--preview`.
- [ ] Malcolm says "cleared to publish" for revision 2; then `published`, `show: true` and that day's date in
      `cleared`.

## Rocketry Lab (one chat, four papers, one at a time)

- [ ] Model Rocket Design (first), then Rocket Propellant Comparison, Reusable Rockets, Rocket Landing Simulation.
      Each takes the next free MSP number when its folder is made (`docs/planned-papers.json` lists them until then).

## Ideas for later papers

- Living in Space (likely next).

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
