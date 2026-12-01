<!-- MSP-002 · Winglets and Induced Drag · revision 2. Plain Markdown only; the builder sets the look. -->

# Introduction

Fuel is one of the largest operating costs of an airline, and every kilogram burned also produces carbon dioxide.
A saving of a few percent per flight therefore becomes significant across thousands of flights a year, and aircraft
designers look closely at every source of drag.

One of the most important is **induced drag**: the drag created as a side effect of producing lift. Winglets, the
upturned or swept extensions at the tips of most modern airliner wings, are designed to reduce it. This paper asks
one question: *how do winglets reduce induced drag, and why are they often chosen instead of a longer wing?*

The paper first explains where induced drag comes from and how it is calculated, then how a winglet reduces it and
why a winglet is preferred to a simple span extension. It then traces the history of the idea, compares the
wingtip devices in airline service, and sets their measured results against their costs in weight, structure and
airport compatibility. It ends with a 1:35 scale model that places seven wingtip designs side by side on one wing.
The paper focuses on large commercial jets, especially the Airbus A320 family and the Boeing 737, for which the most
detailed public data exist.

::: key-findings
- Induced drag comes from the vortices at a wing's tips; it falls as the wing's aspect ratio and span efficiency rise.
- For the same added bending load at the wing root, a winglet gives two to five times the benefit of a longer wing on an untwisted wing, and about 1.5 to 2 times on a twisted one [@heyson1977].
- NASA flight tests in 1979 and 1980 measured 20% less induced drag and a 7% better lift-to-drag ratio with winglets [@spinoff2010].
- In airline service, winglets cut fuel burn by about 3.5 to 5.5% [@southwest2014], and with it carbon dioxide emissions [@spinoff2010; @airbus2013].
- Airport wingspan limits help explain why narrow-body airliners turn their wingtips upward while long-haul aircraft can add span instead.
:::

# Induced drag and wingtip vortices

Induced drag exists because a real wing has tips. At the tips, air escapes from the high-pressure underside to the
low-pressure upper side, and the swirling flow this creates tilts the lift force slightly backwards.

## Where the vortices come from

A wing produces lift by creating lower pressure above it than below it. On an imaginary wing of infinite span, the
air would have nowhere to escape. On a real wing, air near each tip curls around from the lower surface to the
upper surface, forming a pair of counter-rotating **wingtip vortices** [@nasa_induced].

The vortices produce a swirling **induced flow** behind the wing, strongest near the tips. This induced flow
reduces the wing's effective angle of attack and tilts the total aerodynamic force rearwards. The rearward
component of that force is induced drag, sometimes called "drag due to lift" [@nasa_induced].

## The induced drag equation

The induced drag coefficient of a wing is [@nasa_induced]:

$$C_{D,i} = \dfrac{C_L^{2}}{\pi\, e\, A\!R}$$

where $C_{D,i}$ is the induced drag coefficient, $C_L$ the lift coefficient (how much lift the wing produces),
$A\!R$ the aspect ratio (the wingspan squared divided by the wing area, so long and slender wings have a high
aspect ratio) and $e$ the span efficiency factor. The factor $e$ is 1.0 for an ideal elliptical distribution of
lift and about 0.7 for a simple rectangular wing [@nasa_induced].

The equation shows three ways to reduce induced drag: produce less lift, which is not practical because the lift
is needed; increase the aspect ratio; or increase the span efficiency factor. Winglets work mainly on the last two.

## Worked example

The basic wing of the Airbus A320-200, before Sharklets are fitted, has a span of 33.91 m and an area of
122.4 m² [@jenkinson1999]. This example assumes a cruise lift coefficient of 0.5. The two values of $e$ below are
illustrative assumptions, not published A320 figures.

The aspect ratio is

$$A\!R = \dfrac{b^{2}}{S} = \dfrac{33.91^{2}}{122.4} \approx 9.39$$

where $b$ is the wingspan in metres and $S$ the wing area in square metres. With $e = 0.80$ for the wing without
winglets,

$$C_{D,i} = \dfrac{0.5^{2}}{\pi \times 9.39 \times 0.80} \approx 0.0106$$

and with $e$ raised to 0.88 by winglets,

$$C_{D,i} = \dfrac{0.5^{2}}{\pi \times 9.39 \times 0.88} \approx 0.0096$$

Raising the span efficiency factor by 10%, from 0.80 to 0.88, cuts induced drag by about 9%, since
$1 - 0.80/0.88 \approx 0.091$. The size of the cut depends only on the change in $e$, not on the lift coefficient or
aspect ratio chosen. Because induced drag is only one part of an aircraft's total drag, the saving in total fuel
burn is smaller, which agrees with the fuel savings measured in service and reported later in this paper.

# How winglets work

A winglet weakens the wingtip vortex and so reduces induced drag, without making the wing much wider [@nasa_winglets].

## The mechanism

The side forces on a winglet reduce the inflow above the wingtip and the outflow below it [@whitcomb1976]. This
reduces the strength of the tip vortex and makes the flow across the wing more two-dimensional [@nasa_winglets].
Whitcomb linked the resulting cut in drag to a span load that is nearly elliptical [@whitcomb1976], and an
elliptical distribution of lift is the one for which the span efficiency factor $e$ equals 1.0 [@nasa_induced].

## Why not simply make the wing longer

A longer wing also reduces induced drag, because it raises the aspect ratio. The problem is structural. Extending
the span moves lift further from the fuselage, which increases the **bending moment at the wing root**: the bending
load that the wing structure must carry where it joins the fuselage. A larger bending moment needs a stronger,
heavier wing [@heyson1977].

In 1977, NASA researchers compared the two approaches directly [@heyson1977]. For the same increase in wing root bending moment,
a properly designed winglet gave **two to five times** the efficiency gain of a wingtip extension on an untwisted
wing. On a wing with 5° of washout, a twist that lowers the angle of the tip, the advantage was smaller, about 1.5
to 2 times [@heyson1977]. A winglet therefore gets more drag reduction out of the same extra load on the wing.

The same study identified the main design variables [@heyson1977]:

- **Length.** Longer winglets give more benefit, but they increase the root bending moment faster than they increase
  efficiency.
- **Cant angle.** How far the winglet tilts outward from vertical affects both the efficiency gain and the
  structural load.
- **Sweep.** The results support the recommendation that the winglet's sweep should be as great as the wing's sweep.

# From theory to standard equipment

The idea of blocking the flow around a wingtip is over a century old, but winglets became practical only after
NASA research in the 1970s, prompted by the 1973 oil crisis [@spinoff2010].

| Year | Milestone |
|------|-----------|
| 1897 | British engineer Frederick Lanchester conceives wing end-plates to reduce the effect of wingtip vortices [@spinoff2010] |
| 1970s | NASA's Aircraft Energy Efficiency (ACEE) program looks for ways to save fuel after the 1973 oil crisis [@spinoff2010] |
| 1976 | NASA Langley engineer Richard Whitcomb publishes his winglet design, predicting about 20% less induced drag and a 6 to 9% better lift-to-drag ratio [@whitcomb1976; @spinoff2010] |
| 1977 | NASA, the U.S. Air Force and Boeing begin a winglet flight-test program at NASA's Dryden Flight Research Center [@spinoff2010] |
| 1979–1980 | Flight tests on a KC-135 with 2.7 m (9 ft) winglets show 20% less induced drag and a 7% better lift-to-drag ratio, with no adverse effect on handling [@spinoff2010] |
| 1970s | Business-jet makers Learjet and Gulfstream test and use winglets [@spinoff2010] |
| 1989 | Boeing introduces the winglet-equipped 747-400 [@spinoff2010] |
| 1990 | The winglet-equipped McDonnell Douglas MD-11 begins commercial flights [@spinoff2010] |
| 1999 | Aviation Partners Boeing is formed to develop Blended Winglets [@spinoff2010] |
| 2009 | Airbus launches the Sharklet for the A320 family, with first deliveries planned for the end of 2012 [@airbus2009] |
| 2014 | Southwest Airlines flies its first Boeing 737-800 with Split Scimitar Winglets [@southwest2014] |

Table: Milestones in the development of winglets. Source: the references given in each row.

The KC-135 tests mattered because they confirmed Whitcomb's wind-tunnel predictions in real flight. After them,
manufacturers and airlines had the evidence they needed to adopt winglets [@spinoff2010].

# Types of wingtip device

No single wingtip design suits every aircraft, because each has to fit the wing it is attached to. Five main types
are in service on airliners today.

| Device | Description | Example aircraft |
|--------|-------------|------------------|
| Wingtip fence | Arrow-shaped surfaces extending both above and below the tip [@airbus2017] | Airbus A300-600 and A310-300, Airbus's first wingtip devices, and later the A320 family [@airbus2017] |
| Blended winglet | Curves smoothly up from the wing instead of meeting it at a sharp angle [@spinoff2010] | Boeing 737-800, offered with 2.4 m (8 ft) winglets from 2000 [@boeing2000] |
| Sharklet | Airbus's 2.4 m tall upturned wingtip device [@airbus2017] | Airbus A320 family; standard on the A320neo [@airbus2017] |
| Split Scimitar | A Blended Winglet with scimitar-shaped tips and a large strake below [@southwest2014] | Boeing 737-800, with Southwest Airlines from 2014 [@southwest2014] |
| Raked wingtip | No upturned winglet; a highly tapered extension to the wingtip [@boeing2002] | Boeing 777-300ER and 777-200LR, with 1.98 m (6.5 ft) extensions [@boeing2002] |

Table: The five main wingtip devices on airliners. Source: the references given in each cell.

Raked wingtips take a different approach. Instead of turning the tip upward, they add span with a highly tapered
extension [@boeing2002]. For the 777-300ER, Boeing expected a 2% improvement in fuel efficiency, worth as much as
US$140,000 in fuel per aircraft per year, along with a shorter takeoff distance and better climb performance
[@boeing2002]. Boeing
notes that the choice between raked wingtips and winglets depends on the situation and the aircraft model
[@boeing2002].

# Results in service

In airline service, winglets typically save 3.5 to 5.5% of fuel, and NASA cites a general range of 4 to 6%
[@southwest2014; @spinoff2010]. The exact figure depends on the design and on the length of the flights.

## Fuel savings by design

| Design | Aircraft | Reported fuel saving |
|--------|----------|----------------------|
| Blended Winglets | Southwest Boeing 737s | about 3.5% per aircraft [@southwest2014] |
| Split Scimitar Winglets | Southwest Boeing 737-800 | about 5 to 5.5% per aircraft a year [@southwest2014] |
| Sharklets | Airbus A320 family | up to 4%, and up to 185 km (100 nmi) more range [@airbus2013] |
| Winglets in general | Commercial jets | 4 to 6% [@spinoff2010] |

Table: Fuel savings reported for winglets in service. Source: the references given in each row.

Airbus's figure for the Sharklet changed over time. When the program was launched in 2009, it was quoted as at
least 3.5% on longer sectors [@airbus2009]; by 2013 Airbus quoted up to 4% [@airbus2013]. Savings are greatest on
longer flights, because the aircraft spends more of its time in cruise, where the drag reduction matters most.

## Environmental impact

Because burning less fuel means emitting less carbon dioxide, fuel savings translate directly into lower
emissions:

- **Per aircraft.** Airbus estimated that each Sharklet-equipped aircraft saves over 900 tonnes of CO~2~ a year
  [@airbus2013].
- **Per aircraft (Southwest).** A single Southwest 737-700 with Blended Winglets saves about 380,000 L (100,000 US gal) of fuel a
  year [@spinoff2010].
- **Worldwide.** By 2010, Blended Winglets had saved an estimated 7.6 billion L (2 billion US gal) of jet fuel,
  about US$4 billion, and almost 21.5 million tons of CO~2~, as reported [@spinoff2010].

NASA also reports that Aviation Partners Boeing winglets reduce nitrogen oxide emissions by 8% and shrink the noise
footprint around airports by 6.5% [@spinoff2010].

# Engineering trade-offs

Every winglet design has to balance the fuel it saves against added structural load, cost and airport limits.

| Trade-off | What it means | Example |
|-----------|---------------|---------|
| Wing root bending moment | Lift on the winglet acts far from the fuselage, increasing the bending load at the wing root | NASA found that the bending moment rises faster than efficiency as winglets get longer [@heyson1977] |
| Structure and weight | The wing must be strengthened to carry the extra load, which adds mass the aircraft carries on every flight | Airbus's Sharklet retrofit includes reinforcing the wing structure [@airbus2013] |
| Airport size limits | Airports group aircraft by wingspan in an aerodrome reference code | Code letter C covers wingspans from 24 m up to, but not including, 36 m [@nzcaa139] |
| Flight length | The benefit comes mostly in cruise, so short flights gain less | Airbus quoted its Sharklet saving for longer sectors [@airbus2009] |

Table: The main engineering trade-offs of winglets. Source: the references given in each row.

## Why airport limits shape the design

Airports group aircraft by wingspan using an aerodrome reference code; in New Zealand's aerodrome rules, for
example, code letter C covers wingspans from 24 m up to, but not including, 36 m, and code letter D from 36 m
[@nzcaa139]. The A320's span is 34.10 m with wingtip fences and 35.80 m with Sharklets [@airbus_ac_a320], so even
with Sharklets it stays just inside code letter C. Extending the wings outward beyond 36 m would move the aircraft
into a larger code letter [@nzcaa139]. Turning the extra surface upward as a winglet adds efficiency without crossing the span limit. This is
one practical reason narrow-body airliners use upturned winglets, while large long-haul aircraft, which already use
bigger gates, can use raked wingtips that add span instead.

## Why the trade-off is usually worth it

For a busy airliner, the fuel savings are large compared with the cost of the device. A single 737-700 with Blended
Winglets saves about 380,000 L (100,000 US gal) of fuel a year [@spinoff2010], and Boeing expected raked wingtips to
save a 777-300ER as much as US$140,000 in fuel a year [@boeing2002]. Airbus also notes that its Sharklet retrofit
lengthens the aircraft's service life [@airbus2013]. The trade-off is least favourable for aircraft that fly mostly
very short sectors, where little time is spent in cruise.

# A 1:35 comparison model

To show the designs side by side, a 1:35 scale model was designed in CAD with seven interchangeable wingtips on one
common wing section, made to be 3D printed. The wing section represents the outer part of a narrow-body airliner
wing: a 3.75 m section span, 2.5 m root chord, 1.6 m tip chord and 25° of leading-edge sweep at full size. The
model uses the NACA 2412 aerofoil at the tip, thickening to NACA 2413 at the root; in the NACA four-digit
numbering, the last two digits give the thickness as a percentage of the chord [@naca824].

| Tip | Based on | Full-size figure | Model size |
|-----|----------|------------------|------------|
| Plain tip | No device | — | 5 mm cap |
| Wingtip fence | A320 family | Approximated | 21 mm above, 14 mm below |
| Blended winglet | Boeing 737NG | 2.4 m (8 ft) long [@boeing2000] | 70 mm tall |
| Sharklet | Airbus A320 family | 2.4 m tall [@airbus2017] | 69 mm tall |
| Raked wingtip | Boeing 777-300ER | 1.98 m span extension [@boeing2002] | 57 mm extension |
| Split Scimitar | Boeing 737NG | Blended winglet with a lower strake | 70 mm tall, 21 mm strake |
| A350 winglet | Airbus A350 | About 4.4 m tall, an unofficial estimate | 126 mm tall |

Table: The seven tips of the 1:35 model. Source: full-size figures from the references given; model sizes from the model's CAD files.

![The seven tips on the common wing section, drawn at the same camera angle and scale. Grey is the wing section and brass the interchangeable tip. Source: rendered for this paper from the model's CAD files.](figures/model-tips.png)

The differences between the designs show clearly in the model. The Sharklet turns almost vertical in a tight curve,
while the 737's Blended Winglet uses a larger, smoother curve. The raked wingtip stays flat and adds span instead of
height, and the A350 winglet is by far the largest, with a long sweeping curve. Each tip slides into a slot in the
end of the wing, and the wing plugs into a display stand.

![The assembled model: the wing section on its stand with the A320 Sharklet fitted. Source: rendered for this paper from the model's CAD files.](figures/model-assembled.png)

The model is for display and comparison, not an exact replica. All seven tips share one generic wing so that they
can be compared fairly, although a 777 or A350 tip would in reality sit on a much larger wing. The heights and span
extensions follow published figures where they exist, but the exact curvature, sweep and taper of each design are
approximations, because manufacturers do not publish full geometry. Airbus does not publish the height of the A350
winglet, so that tip is sized from an unofficial estimate. The model shows the shapes; it is not meant for
aerodynamic testing.

# Conclusion

Winglets reduce induced drag by weakening the vortices that form at a wing's tips whenever the wing makes lift,
which raises the wing's span efficiency. They are often chosen instead of a longer wing because, for the same added
bending load at the wing root, they give more benefit: two to five times as much on an untwisted wing and about 1.5
to 2 times on a twisted one, according to NASA's 1977 study [@heyson1977]. NASA's KC-135 flight tests in 1979 and
1980 confirmed the idea in real flight, with 20% less induced drag and a 7% better lift-to-drag ratio [@spinoff2010].

In airline service today, winglets save roughly 3.5 to 5.5% of fuel on aircraft such as the A320 and 737, with a
matching cut in carbon dioxide [@southwest2014; @spinoff2010; @airbus2013]. Those savings come at a cost: a stronger and heavier wing structure, and the need to
stay within airport wingspan limits. The range of designs in service, from wingtip fences to Sharklets, Split
Scimitars and raked wingtips, shows that there is no single right answer; each is a compromise between
aerodynamics, structure and the way the aircraft is flown.
