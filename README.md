<p align="center">
  <img src="brand/export/ms-papers-patch-256.png" width="160" height="160" alt="MS Papers / Research mission patch">
</p>

<h1 align="center">MS Papers / Research</h1>

<p align="center"><b>Formal research papers on aerospace and aviation, from proven sources with full citations.</b><br>
By Malcolm Syme · mcsyme11@gmail.com</p>

<p align="center">
  <a href="https://mcsyme11-byte.github.io/Research-Papers/">Read the papers</a> ·
  <a href="https://mcsyme11-byte.github.io/studies/">Studies page</a> ·
  <a href="https://mcsyme11-byte.github.io/">Portfolio</a>
</p>

---

Each paper stands on its own: one question, answered from published, checkable sources, with every claim cited and
every figure's source given. The papers are written to a professional standard, set in one shared style, and
published automatically.

## Papers

<!-- papers:start -->
| No. | Paper | Topic | Status |
|---|---|---|---|
| MSP‑001 | **Greener Aviation** | How aviation can cut its emissions and noise | Published · rev. 2 |
| MSP‑002 | **Winglets and Induced Drag** | How wingtip devices make airliners more efficient | Published · rev. 3 |
| MSP‑003 | **Model Rocket Design** | From requirements to simulation: a high-power rocket worked through by hand and checked in OpenRocket | Published · rev. 1 |
| MSP‑004 | **Rocket Propellant Comparison** | Solid, hybrid and liquid propellants compared from certified and published performance data | Published · rev. 1 |
| MSP‑005 | **Reusable Rockets** | How Falcon 9-style propulsive booster recovery works, and how it compares with parachute recovery | Published · rev. 1 |
| MSP‑006 | **Rocket Landing Simulation** | A parachute descent and a propulsive landing compared in one small simulation of the same rocket | Published · rev. 1 |
| MSP‑007 | **Living in Space** | What microgravity does to the crew, plants and equipment of a long mission, and how current systems keep a crew healthy, fed and able to work outside | Published · rev. 1 |
<!-- papers:end -->

<sub>This table is written automatically from the papers themselves (`dev/update_readme.py`).</sub>

## How a paper is published

1. Each paper lives in its own folder in `papers/`: the text (`paper.md`), its details (`paper.json`), its sources
   (`references.bib`) and its figures (`figures/`).
2. After every push, GitHub checks every paper (citations, figure sources, wording, and an automatic format check
   of the text and of every page of the PDF), builds each published paper's PDF and a picture of every page, and publishes them at
   [mcsyme11-byte.github.io/Research-Papers](https://mcsyme11-byte.github.io/Research-Papers/)
   (`.github/workflows/publish.yml`).
3. The portfolio's Studies page reads the list of published papers from there, so a new paper appears on it a minute
   or two after it is pushed.

A paper is published only after the author has reviewed it and cleared it for publishing: its `paper.json` then
says `"status": "published"`, `"show": true` and the date it was cleared. Drafts are built
too, marked DRAFT on every page, and kept as a download on the GitHub run. They are never published.

## Repository

| Folder | What's in it |
|---|---|
| `papers/` | One folder per paper; `_template/` is the starting point for a new one |
| `dev/papers/` | The builder: checks, the PDF style, the page pictures and the published list |
| `dev/check_wording.py` | Keeps personal details out of this public repository |
| `docs/` | Project notes (format and style), roadmap, history, Claude project setup and hand-offs |
| `brand/` | The mission patch (master copy) |

## Licence

The papers' text and the figures drawn for them are licensed under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Figures from other sources keep their owners'
terms, given in each caption. The name, the patch and the tools are not covered; see [`LICENSE.md`](LICENSE.md).

---

<p align="center">© 2026 Malcolm Syme · mcsyme11@gmail.com<br>
"MS Papers / Research" and its patch are marks of Malcolm Syme.</p>
