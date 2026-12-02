<!-- Greener Aviation (MSP-001). Status: draft. Outline agreed with Malcolm on Dec 1, 2026.
     Section order: Introduction, CO2 per flight, wing efficiency, electric and hybrid aircraft, airport noise,
     discussion, conclusion. The CO2 numbers in Section 2 come from figures/src/co2_calculator.py. -->

# Introduction

Aviation accounted for approximately 2.5% of global carbon dioxide (CO~2~) emissions in 2023, and its absolute emissions are still growing: 47% of all aviation CO~2~ emitted between 1940 and 2019 was emitted after 2000 [@easa2025eaer]. Before the COVID-19 pandemic, direct CO~2~ emissions from aviation rose by an average of 2.3% per year from 1990 to 2019, passing 1,000 megatonnes (Mt) in 2019 [@iea2023aviation]. CO~2~ is not the whole climate effect. Non-CO~2~ emissions, including nitrogen oxides (NO~x~), and the contrails that aircraft form add warming of their own; for air traffic from 1940 to 2018, these non-CO~2~ effects accounted for more than half of aviation's net warming effect [@easa2025eaer].

Aircraft also affect the people who live near airports. The International Civil Aviation Organization (ICAO) describes aircraft noise as the most significant cause of adverse community reaction to the operation and expansion of airports [@icaobalanced]. A greener aviation system therefore has to reduce two things at once: the CO~2~ released per trip, and the noise heard on the ground.

This paper asks one question: **how can aviation cut its emissions and its noise?** It examines four approaches. Section 2 shows how the CO~2~ from a flight is calculated, so that every saving in later sections can be expressed in kilograms of CO~2~. Section 3 looks at wing design. Section 4 examines electric and hybrid-electric aircraft and the limits set by batteries. Section 5 explains how airport noise is measured and reduced, using Calgary International Airport (CYYC) as the example. Section 6 compares the approaches, and Section 7 answers the question.

::: key-findings
- Every kilogram of jet fuel burned releases 3.16 kg of CO~2~, so cutting fuel burn is the most direct way to cut aviation's CO~2~ [@carcorsia].
- On a 926 km (500 nm) flight, ICAO fuel data give about 44–47 g of CO~2~ per seat-kilometre for an ATR 72 turboprop and 69–83 g for an Airbus A320, depending on the number of seats [@icao2010icec; @airbusa320ceo; @atr72].
- Wing technologies each save a few percent of fuel. Laminar-flow wings aim for up to 5%, and new aircraft generations that combine better wings and engines claim about 20% less fuel per seat [@airbus2017blade; @airbusa320neo; @boeing777x].
- Today's batteries store about one-fiftieth of the energy of jet fuel per kilogram, so all-electric aircraft are limited to small aircraft on short routes. Hybrids extend range but still burn fuel.
- Airport noise is managed with quieter certified aircraft, quieter flight procedures and land-use planning. Some measures cut both noise and fuel, but others trade one against the other.
:::

# Measuring the problem: CO~2~ per flight

## From fuel to CO~2~

Burning a hydrocarbon fuel turns its carbon into CO~2~. ICAO's Carbon Emissions Calculator methodology converts fuel burned to CO~2~ with a constant of 3.157, the number of tonnes of CO~2~ produced by burning one tonne of aviation fuel [@icao2010icec]. Canada's aviation regulations, in their rules for determining CO~2~ emissions under the CORSIA Standard, set the fuel conversion factor at 3.16 kg of CO~2~ per kg of Jet-A or Jet-A1 fuel [@carcorsia]. The two agree once rounded to three significant figures, and this paper uses 3.16.

The rule is: **to find the CO~2~ from a flight, find the fuel it burns.**

$$m_{\mathrm{CO_2}} = 3.16\, m_{\mathrm{fuel}}$$

where $m_{\mathrm{CO_2}}$ is the mass of CO~2~ emitted and $m_{\mathrm{fuel}}$ is the mass of jet fuel burned, both in kilograms.

## Comparing aircraft: CO~2~ per seat-kilometre

A large aircraft burns more fuel than a small one but also carries more people over a longer distance. To compare them fairly, the CO~2~ is divided by the seats offered and the distance flown:

$$I_{\mathrm{seat}} = \dfrac{m_{\mathrm{CO_2}}}{N_{\mathrm{seats}}\, d}$$

where $I_{\mathrm{seat}}$ is the CO~2~ intensity per seat-kilometre, $N_{\mathrm{seats}}$ is the number of seats and $d$ is the distance flown in kilometres. Dividing by the passengers actually carried instead of the seats gives the CO~2~ per revenue passenger-kilometre (RPK), which is always higher, because some seats fly empty. ICAO's own calculator divides by passengers, using a load factor for each route group, and also removes the share of fuel used to carry cargo [@icao2010icec].

The rules for choosing between them are:

- To compare **aircraft designs**, use CO~2~ per seat-kilometre. It depends only on the aircraft, its seating and the distance flown.
- To compare **real-world operations or the CO~2~ of one traveller**, use CO~2~ per RPK. It also depends on how full the flights are.

## Worked example

ICAO's methodology publishes the fuel burned by common aircraft types over standard distances [@icao2010icec]. For a 926 km (500 nm) flight, its table gives 3,661 for the Airbus A320, listed under the type code "320" [@icao2010icec]. The table states no unit. This paper assumes the values are kilograms of fuel; this is the paper's own reading, not a unit stated by ICAO, and the results below depend on it. The CO~2~ released is:

$$m_{\mathrm{CO_2}} = 3.16 \times 3{,}661\ \mathrm{kg} \approx 11{,}570\ \mathrm{kg}$$

The A320 typically seats 140 to 170 passengers in two classes and up to 180 at most [@airbusa320ceo]. With 150 seats:

$$I_{\mathrm{seat}} = \dfrac{11{,}570\ \mathrm{kg}}{150 \times 926\ \mathrm{km}} \approx 0.083\ \mathrm{kg} = 83\ \mathrm{g\ per\ seat\text{-}km}$$

The same calculation for the ATR 72 turboprop, which ICAO lists under the type code "AT7", is shown in the table below [@icao2010icec]. The ATR 72-600 seats 72 passengers at a 29-inch seat pitch, or up to 78 at a 28-inch pitch [@atr72].

| Aircraft | Fuel burned (kg) | CO~2~ per flight (t) | Seats | CO~2~ per seat-km (g) |
|---|---:|---:|---:|---:|
| ATR 72 | 999 | 3.16 | 72–78 | 44–47 |
| Airbus A320 | 3,661 | 11.57 | 150–180 | 69–83 |

Table: CO~2~ for a 926 km (500 nm) flight, calculated with the method above. The lower CO~2~ per seat-km is for the larger seat count. Source: calculated for this paper from fuel data in [@icao2010icec], the factor in [@carcorsia] and seat counts in [@airbusa320ceo; @atr72].

Two cautions apply. First, ICAO's fuel table dates from 2010 and describes older versions of these aircraft, so newer models burn less [@icao2010icec]. Second, the table gives fuel for a set distance, so it does not show how the aircraft compare on other route lengths.

## Real-world figures

A global inventory by the International Council on Clean Transportation (ICCT) gives the CO~2~ per RPK actually achieved in 2019 [@graver2020]. On average, passenger aircraft emitted 90 g of CO~2~ per RPK. Narrowbody jets emitted 86 g, widebody jets 89 g and regional aircraft 162 g [@graver2020]. The same study found that newer types such as the A320neo and Boeing 787-9 emit 30% to 50% less CO~2~ per RPK than the least efficient legacy aircraft [@graver2020].

![Average CO~2~ intensity of passenger aircraft by class in 2019, in grams per revenue passenger-kilometre. Source: drawn for this paper from data in [@graver2020].](figures/co2-intensity-by-class.png)

# Wing efficiency

## Why the wing matters

Since CO~2~ follows fuel, any reduction in drag that lowers fuel burn lowers CO~2~ by the same percentage. Drag has several sources. Two matter most for the wing designs in this section: skin friction between the air and the aircraft's surface, and *induced drag*, also called drag due to lift because it only occurs on lifting wings [@nasadrag]. Induced drag, and the use of winglets to reduce it, is the subject of an earlier paper in this series [@syme2026winglets]. This section looks at four other design choices.

## Aspect ratio

Aspect ratio is the square of the wingspan divided by the wing area, and long, slender, high-aspect-ratio wings have lower induced drag than short, low-aspect-ratio wings [@nasainduced]. The cost is weight. NASA's studies of the transonic truss-braced wing add a brace under the wing because it allows a higher aspect ratio at a lower weight than a normal unbraced (cantilever) wing of the same span [@wells2024]. A longer span also needs more room at the gate, which leads to the fourth choice below.

## Sweep

Near the speed of sound, an aircraft can fly slower than sound while the air flowing around it exceeds the speed of sound at some points, forming local shock waves [@nasahisub]. Shock waves bring an extra drag of their own, called wave drag [@nasadrag]. Sweeping the wing helps to avoid these shock waves on wings designed for speeds near the speed of sound, a principle set out in a 1947 NACA report by Robert T. Jones [@jones1947]. Sweep has a cost for the next technology, however: it makes laminar flow harder to keep, because it introduces crossflow across the wing that triggers turbulence [@joslin1998].

## Laminar flow

Near the leading edge of a wing, air moves in smooth layers called a *laminar* boundary layer. Further back, the flow usually becomes *turbulent*, which produces much more skin-friction drag. Laminar flow technologies try to keep the flow laminar over as much of the wing as possible [@joslin1998]. There are three approaches [@krishnan2017]:

1. **Natural laminar flow (NLF):** the wing is shaped so that its pressure distribution keeps the flow laminar. No extra systems are needed, but the surface must be very smooth, and the method works best on wings with little sweep.
2. **Laminar flow control (LFC):** air is sucked through small holes in the skin to hold the boundary layer laminar.
3. **Hybrid laminar flow control (HLFC):** suction is used only near the leading edge, and a natural-laminar-flow shape does the rest. This needs less suction and a simpler system than full LFC.

Airbus tested a transonic laminar-flow wing with its BLADE demonstrator, an A340 fitted with two laminar outer-wing sections, which first flew in September 2017 [@airbus2017blade]. Airbus stated that the technology aims to halve wing friction drag and lower CO~2~ emissions by up to 5% [@airbus2017blade]. Using the method of Section 2, a 5% fuel saving on the A320 flight in the worked example would avoid about 580 kg of CO~2~ per flight.

## Folding wingtips

A longer wing saves fuel in the air, but airport gates limit how wide an aircraft can be on the ground. The Boeing 777-8 and 777-9 solve this with wingtips that fold on the ground. Their carbon-fibre wings span 71.6 m (235 ft), and folding the tips reduces this to 64.6 m (212 ft), so the aircraft fit existing Code E gates [@faa2018folding]. Because no rules for folding wingtips existed, the US Federal Aviation Administration (FAA) issued special conditions requiring, among other things, that the tips be properly positioned and secured before take-off; the folding works on the ground only [@faa2018folding].

Boeing states that the 777-9 will use 20% less fuel and produce 20% lower emissions than the aircraft it replaces [@boeing777x]. That figure combines the new wing with new engines, so it does not measure the folding wingtip on its own. The same caution applies to the A320neo, for which Airbus claims about 20% lower fuel burn and CO~2~ per seat than the previous generation, from new engines, wingtip devices and cabin changes together [@airbusa320neo].

# Electric and hybrid aircraft

## The energy-density problem

An electric aircraft produces no CO~2~ in flight, but it must carry its energy in batteries, and batteries are heavy for the energy they store. The quantity that matters is *specific energy*, the energy stored per kilogram. Jet fuel stores about 43 MJ/kg, or about 12,000 Wh/kg, while today's best lithium-ion battery packs store about 250 Wh/kg, nearly 50 times less [@mukhopadhaya2022]. Electric motors turn stored energy into thrust more efficiently than fuel-burning engines, which narrows the gap only in part [@mukhopadhaya2022].

A second difference makes the problem worse. A fuel-burning aircraft becomes lighter as it burns fuel, but a battery weighs the same when empty as when full. Reserve energy for diversions must also be carried as batteries, and it is counted in the range estimates below [@mukhopadhaya2022].

![Specific energy of jet fuel compared with lithium-ion battery packs today, a pack target thought achievable within a decade, and the pack needed for an A320-sized aircraft to fly 1,111 km (600 nm). Note the logarithmic scale. Source: drawn for this paper from data in [@mukhopadhaya2022; @viswanathan2022; @schafer2019].](figures/specific-energy.png)

The size of the gap sets the size of the challenge. For an aircraft the size of an A320 or Boeing 737 to fly up to 1,111 km (600 nm), battery packs would need at least 800 Wh/kg, more than three times today's level [@schafer2019]. A review in *Nature* concluded that packs approaching 600 Wh/kg may be achievable within the next decade, given sufficient investment aimed at aviation [@viswanathan2022]. NASA researchers project nominal battery *cell* specific energies of 489 Wh/kg by 2030 and 764 Wh/kg by 2050 [@tiede2022]. These are cell figures, not pack figures.

## Where electric flight is realistic

The ICCT modelled three electric aircraft carrying 9, 19 and 90 passengers and calculated how far each could fly after keeping the required reserves [@mukhopadhaya2022]. With today's 250 Wh/kg packs, the 9-seat aircraft could fly 140 km, the 19-seat aircraft 48 km and the 90-seat aircraft only 9 km. Doubling specific energy to 500 Wh/kg raised these ranges to 495 km, 310 km and 281 km [@mukhopadhaya2022].

![Cruise range after reserves of three modelled all-electric aircraft at today's battery specific energy and at double that value. Source: drawn for this paper from data in [@mukhopadhaya2022].](figures/electric-range.png)

Even at 500 Wh/kg, these aircraft could serve only about 0.21% of all passenger RPK [@mukhopadhaya2022]. A larger, A320-sized electric aircraft with 800 Wh/kg packs could replace up to 15% of global RPK and almost 15% of commercial aircraft fuel use [@schafer2019]. Where the electricity comes from also matters. The ICCT found that electric aircraft would cut life-cycle greenhouse gas emissions by 49% to 88% compared with fuel-burning aircraft, with the larger cut when the batteries are charged from renewable sources [@mukhopadhaya2022].

The rule that follows is: **all-electric flight is realistic first for training and small aircraft on short trips; regional routes need hybrids or much better batteries; medium- and long-haul routes need other solutions.**

## Current examples

**Pipistrel Velis Electro.** On 10 June 2020 the European Union Aviation Safety Agency (EASA) certified the Velis Electro, the first type certification of a fully electric aircraft anywhere in the world [@easa2020velis]. It is a two-seat aircraft intended mainly for pilot training.

**Eviation Alice.** The Alice, a nine-passenger electric commuter aircraft, made an eight-minute first flight at Moses Lake, Washington, on 27 September 2022, reaching 1,070 m (3,500 ft) [@eviation2022]. Eviation aimed it at flights of roughly 240 to 400 km (150 to 250 mi) [@eviation2022].

**Heart Aerospace.** Heart's X1 demonstrator first flew on 12 August 2026 at Plattsburgh, New York, on a 27-minute flight using more than one megawatt of electric power; Heart describes it as the largest battery-electric aircraft yet flown [@heart2026x1]. In September 2026 Heart evolved its planned 30-seat ES-30 into the 36-seat ES-36, a *hybrid-electric* design [@heart2026es36]. Heart states a range of 200 km on batteries alone and 1,200 km in hybrid mode, both plus reserves, with entry into service planned for 2031 [@heart2026es36]. In hybrid mode, gas-turbine generators supply part of the electricity, so the aircraft still burns fuel on longer trips [@heart2026es36].

These three examples show the pattern described above. The certified aircraft is a two-seat trainer, the nine-seat commuter has flown only as a prototype, and the regional airliner has turned to a hybrid design to reach useful ranges.

## Beyond batteries

For larger aircraft and longer routes, the main alternatives are sustainable aviation fuels (SAF), which can be used in existing aircraft, and hydrogen. ICAO's analysis of long-term goals found that these drop-in fuels have the largest effect on CO~2~ emissions remaining in 2050, and that hydrogen is not expected to contribute significantly by then, supplying only 1.9% of international aviation's energy in 2050 [@icao2022ltag]. Both are outside the scope of this paper.

# Airport noise: the example of Calgary

## Measuring noise around an airport

A single aircraft flyover is measured in decibels. To describe the noise around an airport over a whole year, the noise of every flight is added together on an energy basis, with extra weight given to night flights because they disturb people more. The result is drawn on a map as *noise contours*, lines joining points that receive the same total noise exposure.

**In the United States**, the standard metric is the day–night average sound level (DNL), the 24-hour average sound level in decibels, in which each flight between 22:00 and 07:00 receives a 10 dB penalty [@faadeskref]. It can be written as:

$$L_{dn} = 10\log_{10}\!\left[\dfrac{1}{86\,400}\left(\sum_{\mathrm{day}} 10^{L_{AE,i}/10} + \sum_{\mathrm{night}} 10^{(L_{AE,j}+10)/10}\right)\right]$$

where $L_{dn}$ is the day–night average sound level in decibels, $L_{AE}$ is the sound exposure level of a single flight event, the first sum is over daytime events $i$, the second is over night-time events $j$, and 86,400 is the number of seconds in a day [@cfr150]. Under US rules, homes are normally compatible with noise below 65 dB DNL [@cfr150].

**In Canada**, Transport Canada uses the Noise Exposure Forecast (NEF). NEF contours are built from each aircraft type's noise level at different distances and the number of movements on each runway by day and by night; the noise from every movement is summed on an anti-logarithmic (energy) basis to give the total exposure at each point [@tc2014tp1247]. The NEF is a *forecast*, normally for five to ten years ahead [@tc2014tp1247]. Transport Canada advises that some annoyance is likely above NEF 25, that complaints are likely to be high above NEF 35, and that new homes should not be built where the NEF exceeds 30 [@tcnef].

The rule for choosing the metric is set by the country: **DNL in the United States, NEF in Canada.** The two use different scales, so a DNL number cannot be compared directly with an NEF number.

## Calgary International Airport

Around Calgary, NEF limits are set in provincial law, the Calgary International Airport Vicinity Protection Area (AVPA) Regulation, which Alberta first enacted in 1979 [@calgaryavpa]. The regulation divides land near the airport into NEF areas and prohibits uses that are sensitive to noise in each one.

| NEF area | Uses prohibited (selected) |
|---|---|
| 25–30 | Campgrounds |
| 30–35 | Residences, schools, medical care facilities, campgrounds |
| 35–40 | As above, plus day cares, outdoor fairgrounds and outdoor sports venues |
| 40 and above | As above, plus clinics, halls and auditoriums, places of worship and outdoor eating areas |

Table: Land uses prohibited in each Noise Exposure Forecast area around Calgary International Airport under the AVPA Regulation, as amended in 2021. Source: [@calgaryavpa].

Existing homes inside the NEF 30 contour are allowed to remain, but new residential lots cannot be created there [@calgaryavpa]. Buildings that are permitted inside the protection area must meet the exterior sound-insulation requirements of Part 11 of the National Building Code (Alberta Edition) [@calgaryavpa]. The regulation was amended in 2019 and 2021, including changes to the NEF contour areas [@calgaryavpa].

## What reduces noise contours

ICAO's *Balanced Approach* groups the ways of reducing aircraft noise into four elements: reducing noise at the source, land-use planning and management, noise abatement operational procedures, and operating restrictions on aircraft [@icaobalanced]. Calgary's AVPA Regulation is an example of the second. The other three are described below.

**Quieter aircraft.** ICAO sets noise limits that every new aircraft type must meet, and has tightened them several times. The Chapter 14 standard is 7 EPNdB (cumulative) stricter than the previous Chapter 4, and applies to new types submitted for certification from 31 December 2017, or 31 December 2020 for aircraft under 55 tonnes [@icao2013ch14]. Manufacturers report large reductions from new aircraft: Airbus claims a 50% smaller noise footprint for the A320neo than for the previous generation [@airbus2025facts], and Boeing claims a 40% smaller noise footprint for the 777-9 than the aircraft it replaces [@boeing777x].

**Quieter procedures.** In a conventional approach, an aircraft descends in steps and must add thrust, and therefore noise, to fly each level segment. In a *continuous descent approach* (CDA), the aircraft descends without levelling off. A flight test at Louisville International Airport found that a CDA reduced noise at seven points along the flight path by 3.9 to 6.5 dBA and cut the fuel used during the approach by 180 to 230 kg (400 to 500 lb) [@clarke2004]. A 3 dB reduction halves the acoustic energy [@clarke2004].

**Routes and times.** At Calgary, NAV CANADA trialled an extra set of departure headings for jets departing south from runways 17L and 17R, which turn aircraft over commercial land so that they gain height before passing over homes [@navcanada2023]. The post-implementation review found that measured noise fell in the affected neighbourhoods, and noted shorter track distances and lower greenhouse gas emissions [@navcanada2023]. The headings were made permanent, but they are not used between midnight and 06:00, because residents reported a greater impact overnight [@navcanada2023].

# Discussion

## Comparing the approaches

The four approaches differ in how much they cut, how soon, and for which flights.

- **Better wings and engines** apply to the aircraft that carry most passengers today. Each wing technology adds a few percent, such as up to 5% for laminar flow [@airbus2017blade], and a new generation of aircraft combining wing and engine improvements claims about 20% less fuel per seat [@airbusa320neo; @boeing777x]. The limit is time: airlines replace aircraft slowly, so the full saving takes years to reach the whole fleet.
- **All-electric aircraft** remove CO~2~ in flight entirely, but only for small aircraft on short routes. Even with batteries twice as good as today's, they could serve only about 0.2% of passenger traffic [@mukhopadhaya2022]. Their CO~2~ benefit also depends on how the electricity is generated [@mukhopadhaya2022].
- **Hybrid-electric aircraft** such as the ES-36 extend electric operation to regional routes, while still burning fuel when they fly beyond their battery range [@heart2026es36].
- **Fuels** were found by ICAO to have the largest effect on the CO~2~ remaining in 2050 [@icao2022ltag].

The worked example in Section 2 shows why fuel matters for every one of these approaches. Because CO~2~ is a fixed multiple of fuel burned, any percentage saving in fuel is the same percentage saving in CO~2~, whether it comes from the wing, the engine or the flight path.

## Trade-offs between goals

Some measures improve noise and CO~2~ together. The continuous descent approach tested at Louisville lowered both noise and fuel burn [@clarke2004], and Calgary's alternate departure headings reduced noise for neighbourhoods while shortening track distances [@navcanada2023].

Other measures trade one goal against another. ICAO's independent experts on noise technology drew attention to the interdependency between noise and fuel burn: an engine or aircraft designed for the lowest fuel burn is not always the quietest [@icao2019env]. For this reason, ICAO's environmental committee began, for the first time, to review the noise and CO~2~ standards for aircraft at the same time [@easastandards]. Calgary shows a smaller trade-off at a single airport: the departure headings that save track distance are switched off from midnight to 06:00 to protect residents' sleep [@navcanada2023].

Finally, CO~2~ is not aviation's only climate effect. Non-CO~2~ effects such as contrails accounted for more than half of aviation's net warming effect from 1940 to 2018, and their estimates are far less certain, with uncertainties up to eight times larger than for CO~2~ [@easa2025eaer].

# Conclusion

Aviation can cut its emissions and noise, but no single measure is enough. For CO~2~, the rule is simple: every kilogram of jet fuel burned produces 3.16 kg of CO~2~, so every fuel saving is an equal CO~2~ saving [@carcorsia]. Better wings, through higher aspect ratio, laminar flow and folding wingtips, each save a few percent, and new aircraft generations that combine wing and engine improvements claim about 20% less fuel per seat [@airbusa320neo; @boeing777x]. All-electric aircraft remove CO~2~ in flight but are limited by battery specific energy, about one-fiftieth of jet fuel's, to small aircraft on short routes; hybrid-electric designs stretch this to regional routes. For noise, airports such as Calgary combine quieter certified aircraft, quieter procedures, carefully chosen routes and land-use rules based on noise contours. The greatest gains come where a measure reduces both fuel and noise, as continuous descent approaches do; where the two conflict, the choice has to be made deliberately, airport by airport.
