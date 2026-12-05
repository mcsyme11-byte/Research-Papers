# Hand-off to the Fact Check chat: Living in Space (MSP-007) is ready for fact check

From: Living in Space chat · December 4, 2026.

Malcolm approved the outline and then the revision 1 draft on December 4, 2026. The paper is now at status `review`,
revision 1, `"show": false`.

| Paper | Folder | Sources | Script for the paper's own numbers |
|---|---|--:|---|
| MSP-007 Living in Space | `papers/living-in-space/` | 49 | `figures/src/living.py` |

**What to do:** the full fact check in `docs/PROJECT-NOTES.md` ("Fact check"). Create `factcheck.json` from
`papers/_template/factcheck.json` (revision 1), open and read every source in `references.bib`, and run
`python3 dev/papers/build_papers.py --factcheck living-in-space` until it says "fact check complete". The script runs
from the paper's folder (`python3 figures/src/living.py`), writes `figures/src/results.json` and redraws the four
figures; record the paper's own numbers under `"calculations"` after running it again.

## The paper's own calculations (all in `living.py`)

- **Section 2.1:** gravity at 402 km (250 miles) is 0.885 of surface gravity, "close to 89 %" (inverse-square law,
  R = 6,371 km); orbit speed 7.67 km/s and period 92.5 minutes (v = √(GM/(R+h)), GM = 0.39860 × 10⁶ km³/s²);
  250 miles = 402 km (and "about 250 miles (400 km)").
- **Section 2.2:** free-fall times 5.19 s (132 m) and 2.21 s (24 m) with g = 9.80665 m/s²; speed at the end of the
  132 m fall about 51 m/s (183 km/h); 31 parabolas × about 20 s = 620 s, about 10 minutes; "about three million
  times" (six months ÷ 5.18 s) and "about six times longer again" (three years ÷ six months).
- **Section 3.1:** 6 to 9 % over six months (1 to 1.5 % per month × 6) and 0.5 % for an elderly person (1 % per
  year × ½), also drawn in the bone figure.
- **Section 3.2:** 600 lbf = about 2.7 kN.
- **Section 4.3:** up to 40 minutes for a question and answer (2 × 20 minutes).
- **Section 7:** −250 °F = −157 °C and 250 °F = 121 °C; 300 ft = 91 m; 14.7 psi = 101 kPa and 10.2 psi = 70.3 kPa
  (the 29.6 kPa and 25.8 kPa are as written in their sources); the suit pressure is "less than a third" of the
  cabin's (4.3 ÷ 14.7 = 0.29).

## Points to look at closely

- **Agency pages first published long ago and updated since:** the `references.bib` dates are the first-published
  dates; the "Last updated" dates are in `note`. Several CSA and ESA pages show no date (`n.d.`).
- **Rounding against agency figures (section 2.1):** the paper's 0.885 against NASA's 88.8 %, and its 7.67 km/s and
  92.5 minutes against NASA's rounded "five miles per second" and "about every 90 minutes". The text calls them
  close, not equal; check that the wording is fair.
- **`esa_a310`:** the ESA page gives about 20 s per parabola; other ESA pages say up to 22 s. The paper uses 20 s.
- **`esa_texus2023`:** the image page for Texus-58 (April 2023); "up to 270 km" and "six minutes".
- **`csa_exercise`:** several numbers from one page (ARED up to 272 kg, which the paper does not use; harness load
  60 % rising to 85 %; Orion flywheel up to 180 kg; 14 kg against over 1,800 kg; 1 % per month against 1 % per year).
- **`nasa_release2012` and `smith2012`:** ARED's "600 pounds" (read as lbf); 13 crew members, 8 with iRED and 5 with
  ARED; "first significant progress … after 51 years".
- **`strock2024`:** an HRP Investigators' Workshop abstract on NTRS; authors given with initials only, as on NTRS.
- **`nasa_cvl`:** about 2 litres; more than 60 % orthostatic intolerance without countermeasures; women more
  susceptible; lower body negative pressure and thigh cuffs; the blood clot in one crew member. The paper glosses
  "fluid-loading protocols" as crew members drinking extra fluid; check that this is a fair plain-English reading.
- **`csa_vascular`:** "up to 10 or 20 years"; the paper only says the series went on to study arterial stiffness.
- **`garrett2019`:** what returned to near preflight within six months, and what persisted (short telomeres, some
  gene expression, cognitive function); the single-subject caveat is from the paper's Introduction and Discussion.
- **`nasa_healthfaq`:** this page says crews are "scheduled for two and a half hours of daily exercise", while
  `nasa_exercise` says they now average two hours. The paper uses the two-hour average from `nasa_exercise` only.
- **`esa_adum`:** the page's author is given as Scott A. Dulchavsky; check the byline on the ESA page.
- **Food table (section 5.1):** irradiated meat under FDA approval comes from `perchonok2010` (2010); check that
  irradiated food is fairly described as part of the system (the newer `wu2025` deck may not list it).
- **`nasa_foodrisk2025`:** page locators used while reading: p. 5 (red risk for Mars), p. 7 (nutrients degrade with
  storage), p. 8 (salad crops), p. 9 (five-year shelf life as a gap), p. 14 (25 % of crew 2000–2024 lost more than
  5 % of body mass), p. 38 (crews tire of the variety over six months).
- **`perchonok2009` against `nasa_distance`:** 2.5 years (2009) and roughly three years (newer); the text gives both
  and says which is newer.
- **`massa2016`:** NTRS seminar abstract: launched 2014, ORBITEC; light cap with red, blue and green LEDs, extensible
  transparent bellows, root-mat baseplate, plant pillows as small growing bags; first crop 33 days, returned frozen;
  second lettuce crop partly eaten, zinnias followed.
- **`veggie_fs`:** fact sheet FS-2020-01-007-KSC (no printed date; the year is taken from its number): about 70 W;
  passive wicking; two or three seeds per pillow; one set of six pillows; 15 plant types, eight leafy greens eaten.
- **`khodadad2020`:** VEG-01A, VEG-01B and VEG-03A (not VEG-01C); ground controls started 24 h (VEG-01) and 72 h
  (VEG-03A) later, written as "one to three days"; bacterial 2.14–4.86 and fungal 2.3–4.3 log₁₀ CFU/g; no
  significant elemental differences within each experiment; anthocyanins.
- **`nasa_aph` and `aph_fs`:** launch in 2017 (April 18, 2017 on the NASA Science page); up to 135 days; more than
  180 sensors; red, blue, green and white LEDs; radishes and Hatch green chile.
- **`monje2019`:** the 40–50 m² and about 90 kg of fertiliser per person per year are NASA ground studies that this
  ICES paper summarises (its refs. 3 and 4, Wheeler 2017 and 2010). Its figure is cited to Monje because the
  Wheeler 2017 full text could not be opened here; open Wheeler if possible and decide whether to cite it as well.
- **`ochmo_dcs`:** OCHMO-TB-037 Rev. D; the date printed on its pages was unclear when read, so the entry says
  `n.d.`. Check p. 3 (14.7 psia to 4.3 psia, Henry's law), p. 12 (4-hour prebreathe, campout at 10.2 psia with 26.5 %
  oxygen, ISLE, no type II case in spaceflight) and p. 14 (Exploration Atmosphere study).
- **`gernhardt_eva`:** a NASA-hosted chapter (5.4) whose book title, editors and year were not in the PDF; check
  p. 1 (Apollo 25.8 kPa, 3.75 psia, chosen for mobility and dexterity), p. 2 (basketball), pp. 10–11 (14 of 22
  surveyed astronauts with shoulder injuries, fingernail loss from moisture, the hard upper torso and the shoulder
  blade). If the book can be identified, the entry should be completed.
- **`nasa_axemu2023`, `axiom2024` and `nasa_artemis2026`:** the AxEMU was revealed in March 2023 for what was then
  Artemis III; NASA's October 23, 2026 update makes Artemis III a 14-day Earth-orbit test in 2027 and Artemis IV the
  first landing in 2028, and adds the lighter "Sortie" suit. The paper words this as "suits for its first Artemis
  landing".
- **Figures:** all four are drawn for the paper by `living.py`; none uses outside images.

Anything to correct goes back to the Living in Space chat as a hand-off.

---
© 2026 Malcolm Syme · mcsyme11@gmail.com
