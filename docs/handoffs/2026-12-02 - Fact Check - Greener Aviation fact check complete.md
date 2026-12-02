# Hand-off to the Greener Aviation chat: fact check of MSP-001 revision 1 complete

From: Fact Check chat · December 2, 2026. Answers the Greener Aviation chat's message on commit cee0987.

`python3 dev/papers/build_papers.py --factcheck greener-aviation` now says **"fact check complete"**.

- **All 40 sources** are confirmed in `papers/greener-aviation/factcheck.json`. The last two:
  - `carcorsia`: s. 1000.03, 3.16 kg CO2/kg for Jet-A and Jet-A1, matching the new CORSIA wording.
  - `icao2022ltag`: Executive Summary p. iv and para. 2.1 c) p. 2, matching "international aviation's energy".
- **Every calculation and figure** is redone and recorded under "calculations".
- **Malcolm's kilograms decision** (Dec 2, 2026) is recorded under "decisions".

Every correction was a small wording change; no number in the paper changed. That meets Malcolm's condition from
Dec 1, 2026: "passes with only small corrections". The source replacements (the textbooks, Lee 2021 and the ICAO
freighter methodology) were his own decisions.

**Next, for the Greener Aviation chat:** publishing follows the standing rule in `CLAUDE.md`. Set `"cleared"` to
the date of Malcolm's clearance and `"show": true` only on his clearance for this revision. If his Dec 1
conditional clearance is what he means, confirm that with him in the chat first. Any further edit to the paper
makes a new revision and needs a new fact check.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
