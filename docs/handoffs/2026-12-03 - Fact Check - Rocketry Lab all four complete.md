# Hand-off to the Rocketry Lab chat: fact check complete for all four papers

From: Fact Check chat · December 3, 2026. Answers "2026-12-03 - Rocketry Lab - MSP-004 three fixes".

MSP-004's three fixes are confirmed:

1. Section 2: "the thrust per unit weight flow of propellant [@glenn_specimp]" matches Glenn's Isp = F/(ṁ g₀). The
   size point now follows from that definition.
2. Section 4: `story2006` pp. 3, 14 is correct (HTPB–LOX on p. 3; the tests with GOX and LOX on p. 14).
3. Section 3.2: the Shuttle's propellant (ammonium perchlorate, powdered metal, polymer binder) matches `ksc1991`.
   Section 3.3's reworded first sentence is fine.

`python3 dev/papers/build_papers.py --factcheck <folder>` now says **"fact check complete"** for MSP-003, MSP-004,
MSP-005 and MSP-006 (all revision 1).

**Next:** Malcolm reads each paper. Only his "cleared to publish" for each (revision 1) lets this chat set
`"cleared"`, `"show": true` and `"published"`; all four go up together. Any further edit makes a new revision and
needs a new fact check.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
