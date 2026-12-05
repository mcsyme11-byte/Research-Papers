# Introduction

A crew on the International Space Station (ISS) floats, eats from sealed pouches, exercises for hours each day and
steps outside only inside a pressurised suit. None of this is a convenience. Each is an answer to one fact: in
orbit, the people, plants and equipment of a mission are all in continuous free fall, so the weight that shapes
bodies, guides roots and holds fluids in place on Earth is missing. A typical ISS mission lasts about six months
[@nasa_healthfaq]. A crew bound for Mars would be away from Earth for roughly three years, with a communication
delay of up to 20 minutes each way [@nasa_distance]. Everything learned in low Earth orbit about keeping people
healthy, fed and able to work outside is therefore a rehearsal for a much harder problem.

This paper asks: **what does microgravity do to the people, plants and equipment of a long mission, and how do
current systems keep a crew healthy, fed and able to work outside?** Section 2 explains what weightlessness is and
the ways of making and studying it, from drop towers to the ISS. Section 3 describes what it does to the human body
and how crews counter it. Section 4 covers how astronaut health is monitored, and section 5 how food is chosen,
packed and kept safe. Section 6 turns to plants: how they sense gravity and what crops grown on the ISS have shown.
Section 7 treats the spacesuit as a small spacecraft and sets out its main design trade-offs, and section 8 answers
the question.

Space radiation is a hazard of every long mission, but it is a subject of its own and is left to a later paper in
this series on off-world bases. Rocket recovery and propulsion are covered in earlier papers of the series and are
not repeated here.

::: key-findings
- Weightlessness in orbit is not an absence of gravity. At the ISS's height gravity is still close to nine-tenths
  of its strength on the ground; the crew floats because the station and everything in it are falling around Earth
  together [@nasa_microgravity].
- Without gravity's load, bones lose on average 1 to 1.5 % of their density per month, muscles and aerobic
  fitness decline, about 2 litres of fluid move towards the head, and about 70 % of ISS crew members show swelling
  at the back of the eye [@nasa_bonerisk; @strock2024; @nasa_cvl; @nasa_sansrisk]. Daily exercise on purpose-built
  machines, enough food and vitamin D, and close monitoring hold most of these losses in check on six-month
  missions, but not all of them [@smith2012; @strock2024].
- The ISS food system relies on about 200 shelf-stable foods with a three-year shelf life; a Mars mission needs
  food that stays safe, nutritious and acceptable for five years, which no current system yet achieves
  [@wu2025; @nasa_foodrisk2025].
- Plants can be grown and eaten in orbit: lettuce grown in NASA's Veggie unit was safe to eat and similar to
  lettuce grown on the ground, but present systems can only supplement a diet, not supply it
  [@khodadad2020; @monje2019].
- A spacesuit is a small spacecraft. Its low pressure, 29.6 kPa (4.3 psi), lets the wearer move, at the cost of
  hours of oxygen prebreathing to avoid decompression sickness; every new suit trades mobility, mass, protection
  and preparation time against one another [@nasa_emu_fs; @gernhardt_eva; @ochmo_dcs].
:::

# Making and studying weightlessness

## Free fall, not zero gravity

Gravity does not stop at the edge of the atmosphere. Earth's gravitational field at about 250 miles (400 km) above
the surface is 88.8 % of its strength at the surface [@nasa_microgravity]. The same result follows from the
inverse-square law of gravitation:

$$\dfrac{g(h)}{g_0} = \left(\dfrac{R}{R+h}\right)^{2}$$

where $g(h)$ is the acceleration due to gravity at height $h$, $g_0$ its value at the surface and $R$ Earth's
radius. With Earth's mean radius of 6,371 km [@nssdc_earth] and a height of 402 km (250 miles), the ratio is 0.885,
or close to 89 %, in line with NASA's figure.

Objects in an orbiting station float because they are in free fall: the condition of microgravity comes about
whenever an object falls with exactly the acceleration due to gravity [@nasa_microgravity]. The station, its crew
and an apple let go by an astronaut all fall at the same rate, so nothing moves relative to anything else; what
remains is a very small residual acceleration that NASA puts at about one millionth of normal gravity, written $1 \times 10^{-6}\,g$ [@nasa_microgravity]. "Zero gravity" is therefore a misleading name, and this paper uses
microgravity or weightlessness.

The station does not hit the ground because it is moving sideways fast enough that the surface curves away beneath
it as quickly as it falls. For a circular orbit the required speed is

$$v = \sqrt{\dfrac{GM}{R+h}}$$

where $GM$ is Earth's gravitational parameter, $0.39860 \times 10^{6}$ km³/s² [@nssdc_earth]. At a height of 402 km
this gives 7.67 km/s and an orbital period of 92.5 minutes, close to NASA's rounded figures of five miles per second
and an orbit about every 90 minutes, or 16 orbits a day [@nasa_issfacts]. Microgravity on the ISS is thus the steady
state of an object that never stops falling.

## Ways to make weightlessness

Because microgravity is free fall, it can be made on Earth for as long as something can be allowed to fall. Each
method trades time in weightlessness against cost and how often it can be repeated, and the ground-based methods are
used to test hardware and ideas before they fly [@glenn_22tower].

**Drop towers.** NASA Glenn Research Center's Zero Gravity Research Facility lets an experiment fall 132 m (432 ft)
in a vacuum, giving 5.18 s of microgravity at less than 0.00001 g [@glenn_zgrf]. The vacuum removes air drag, which
is why the gravity level is so low; at the bottom the experiment is stopped at a mean deceleration of 35 g, and the
facility makes one drop per day [@glenn_zgrf]. Glenn's smaller 2.2 Second Drop Tower drops a package 24 m (79 ft)
through air inside a drag shield, reaching less than 0.001 g and allowing twelve drops a day [@glenn_22tower]. Both
times follow from the free-fall equation:

$$t = \sqrt{\dfrac{2h}{g}}$$

which is the familiar $h = g t^{2}/2$ solved for the time $t$, where $h$ is the height of the fall and $g$ the acceleration due to gravity. With $g = 9.80665$ m/s² [@nssdc_earth], a 132 m fall takes 5.19 s and a 24 m fall 2.21
s, both within a few hundredths of a second of the facilities' published times. The equation also shows why drop
towers cannot do much better: doubling the time needs four times the height, and the 132 m fall already ends at
about 51 m/s (183 km/h).

**Parabolic flights.** An aircraft can fall for longer. ESA's Airbus A310 Zero-G pulls up to about 50° at about 1.8
g, then reduces thrust to just cancel drag so that the aircraft follows a free-fall parabola lasting about 20 s
[@esa_a310]. It generally flies 31 parabolas per flight, separated by rest periods at normal gravity, and can also
fly shallower parabolas giving about 0.16 g for about 23 s or 0.38 g for about 30 s [@esa_a310]. ESA uses such
flights to simulate the Moon's gravity, about one-sixth of Earth's, for lunar research [@esa_moonflight]. Added
together, 31 parabolas of about 20 s give 620 s, or about 10 minutes, of weightlessness per flight, in short pieces.

**Sounding rockets.** A rocket fired on a ballistic arc is weightless from the end of its burn until it re-enters. A
Texus sounding rocket climbs as high as 270 km and gives its experiments about six minutes of weightlessness
[@esa_texus2023], and ESA's sounding rockets can carry 100 kg experiments to 750 km with up to 13 minutes of
microgravity [@esa_sounding].

**Orbit.** Only an orbiting spacecraft gives weightlessness for weeks, months or years, which is what living in
space requires.

**Simulation for living things.** For plants and cells, a further ground method does not remove gravity at all. A
clinostat turns a sample slowly about a horizontal axis so that, from the sample's point of view, gravity keeps
changing direction; such devices do not abolish the 1 g force but average its direction over time [@herranz2013].
Clinostats are discussed with plants in section 6.

| Platform | Weightless time | Residual gravity | Repeatable |
|---|---|---|---|
| 2.2 Second Drop Tower (NASA Glenn) | 2.2 s | below 0.001 g | 12 drops a day |
| Zero Gravity Research Facility (NASA Glenn) | 5.18 s | below 0.00001 g | 1 drop a day |
| Airbus A310 Zero-G (ESA) | about 20 s per parabola | not given | 31 parabolas a flight |
| Texus sounding rocket (ESA) | about 6 min | not given | one flight per rocket |
| ESA sounding rockets, longest | up to 13 min | not given | one flight per rocket |
| International Space Station | months | about $10^{-6}$ g | continuous |

Table: Ways of making weightlessness. Source: [@glenn_22tower; @glenn_zgrf; @esa_a310; @esa_texus2023; @esa_sounding; @nasa_microgravity].

![How long each method gives weightlessness, on a logarithmic scale; the parabolic-flight total adds up 31 separate parabolas, and the Mars bar is the total time away from Earth. Source: drawn for this paper from data in [@glenn_22tower; @glenn_zgrf; @esa_a310; @esa_texus2023; @esa_sounding; @nasa_healthfaq; @nasa_distance].](figures/weightless-time.png)

The figure shows the problem that the rest of this paper is about. A typical ISS mission lasts about three million
times longer than a fall in NASA's largest drop tower, and a Mars mission about six times longer again. Ground
methods can test how a flame or a fluid behaves in the first seconds of free fall, but only long stays in orbit can
show what months of weightlessness do to a body, a crop or a suit.

## Rules: choosing a way to study weightlessness

1. **A process that settles in seconds** (a flame, a liquid surface, a mechanism unfolding): use a **drop tower**.
   It can be repeated many times and gives the lowest residual gravity of any ground method [@glenn_zgrf].
2. **A person, or hardware that a person operates**: use a **parabolic flight**. About 20 s at a time is enough to
   practise a task or test a tool, and the shallower parabolas can give partial gravity for lunar research
   [@esa_moonflight].
3. **An experiment that needs a few minutes without interruption**: use a **sounding rocket**.
4. **Anything about long-term change** (bones, muscles, eyes, plant growth over a life cycle): only **orbit** will
   do.
5. **A plant or cell experiment being prepared for orbit**: start on a **clinostat** on the ground, and treat its
   results as a guide that a flight must confirm [@herranz2013].

# The body in microgravity

On Earth the skeleton, muscles, heart and blood vessels all work against gravity every moment a person is upright.
In orbit that load disappears, and the body adapts to the conditions it is in. The adaptations are sensible for life
in weightlessness, but they leave a crew weaker for a return to gravity or a landing on the Moon or Mars. This
section takes the main systems in turn: bone, muscle and aerobic fitness, the fluid shift and the eye, and the heart
and blood vessels.

## Bone

In microgravity, weight-bearing bones such as the spine and hips no longer need to be as strong to support the body,
and on average bones lose between 1 % and 1.5 % of their density each month during four-to-six-month missions
[@nasa_bonerisk]. The Canadian Space Agency gives the comparison plainly: despite a rigorous exercise regime,
astronauts lose an average of 1 % of their bone density per month in space, whereas an average elderly person on
Earth loses 1 % per year [@csa_exercise]. Over six months, losses at these average rates add up to 6 to 9 %, against
about 0.5 % for an elderly person over the same time.

![Bone density change over a six-month mission at the average rates reported for four-to-six-month missions, compared with an elderly person on Earth. The straight lines are simple multiplication of the monthly rates; individual astronauts vary. Source: drawn for this paper from data in [@nasa_bonerisk; @csa_exercise].](figures/bone-loss.png)

The loss matters because it can make crew members susceptible to fractures and to premature osteoporosis, and NASA
notes that more research is needed to learn whether the rate persists on much longer missions [@nasa_bonerisk]. A
crew that lands on Mars after months in transit would be doing physical work on weakened bones, far from any
hospital.

The response is exercise, nutrition and, possibly, medication. A 2012 study of 13 ISS crew members compared those
who exercised with an interim resistive device with those who had the newer Advanced Resistive Exercise Device
(ARED), and found that resistance exercise, with adequate energy intake and vitamin D, can maintain bone in most
regions during 4- to 6-month missions [@smith2012]. NASA described the result as the first significant progress in
protecting bone through diet and exercise after 51 years of human spaceflight [@nasa_release2012]. NASA studies have
also found that medications such as bisphosphonates could help reduce some spaceflight-induced bone loss
[@nasa_bonerisk].

## Muscle and aerobic fitness

Muscles that hold the body upright on Earth have little to do in orbit. Even with the current exercise programme,
maximal aerobic capacity, lower-body muscle cross-sectional area and strength all decrease by about 10 to 15 % after
long-duration ISS missions [@strock2024]. The same work notes that exploration missions could last up to 3 years, so
the time course of these losses matters [@strock2024].

The ISS therefore carries a gym, and crew members now average two hours of exercise per day [@nasa_exercise]. Its
three main machines each address a different system:

| Device | What it is | What it protects | Key feature |
|---|---|---|---|
| ARED (Advanced Resistive Exercise Device) | Resistance machine, installed 2008 | Bone and muscle strength | Two vacuum cylinders give a nearly constant load, up to about 2.7 kN (600 lbf); a flywheel imitates the inertia of real weights |
| T2 treadmill | Second-generation treadmill | Heart, muscle and bone | A harness pulls the runner down with a load that starts at 60 % of body weight and rises to 85 % |
| CEVIS (Cycle Ergometer with Vibration Isolation and Stabilization) | Exercise bicycle, installed 2001, upgraded 2023 | Heart and circulation | Friction resistance; no seat is needed |

Table: The main exercise devices on the ISS. Source: [@nasa_exercise; @nasa_release2012; @lamoreaux2006; @csa_exercise].

Making exercise work without weight takes engineering. On Earth a barbell resists because gravity pulls on its mass.
ARED instead uses two vacuum cylinders, 20.3 cm (8 in) across, whose pistons have vacuum on one side and cabin
pressure on the other, giving a nearly constant resisting force, with a flywheel added to imitate the inertia felt
when lifting a real weight [@lamoreaux2006]. On the treadmill, the harness is what keeps the runner on the belt at
all [@csa_exercise].

Even ten hours of exercise a week did not fully stop the loss of muscle and bone, and evidence from Earth that
short, high-intensity exercise is more effective led to the SPRINT study, which found similar outcomes with shorter
workouts that save crew time [@nasa_exercise]. Time and mass are the limits for longer missions. Inside the Orion
spacecraft, Artemis crews are to do a 30-minute workout nearly every day on a flywheel device that works like a
yo-yo and gives up to 180 kg of resistance; it weighs 14 kg, against more than 1,800 kg for the ISS exercise
equipment [@csa_exercise]. A Mars spacecraft will need machines closer to Orion's in mass that still protect bones
as well as the ISS gym does.

## The fluid shift and the eye

On Earth, gravity pulls blood and other body fluids towards the feet. On entering weightlessness, about 2 litres of
fluid move from the lower to the upper body, and many astronauts describe a sensation of fullness in the face and
head when they first arrive [@nasa_cvl]. The body senses the extra fluid in the upper body and responds by reducing
its total blood volume [@nasa_cvhealth].

The shift also reaches the eyes and brain. Chronic weightlessness can move blood and cerebrospinal fluid towards the
head, which can lead to swelling of the optic nerve, folds in the retina, flattening of the back of the eye and
swelling in the brain; together these changes are called spaceflight associated neuro-ocular syndrome, or SANS
[@nasa_sansrisk]. Approximately 70 % of astronauts on the ISS show some swelling at the back of the eye, and the
risk of SANS is higher on longer missions [@nasa_sansrisk]. Some astronauts have only mild changes while others have
clinically significant outcomes, and the long-term effects are still being investigated [@nasa_sansrisk].

Countermeasures under study aim to pull fluid back towards the legs. NASA's Cardiovascular and Vision Laboratory has
tested lower body negative pressure, which lowers the pressure around the legs and lower body, and veno-occlusive
thigh cuffs [@nasa_cvl]; astronauts can also wear special trousers that use pressure differences to pull blood back
into the abdomen and legs [@nasa_cvhealth]. On Earth, the effects of the fluid shift are reproduced for research by
bed rest with the head tilted six degrees down for weeks or months [@nasa_sansrisk]. The same laboratory's
ultrasound studies of the veins that drain the head found slow, stagnant blood flow in some crew members, and a
blood clot in one [@nasa_cvl].

## The heart and blood vessels

In weightlessness the heart changes shape from an oval to a rounder form [@nasa_cvhealth]. Blood volume falls, and
the loss of blood volume together with some atrophy of the heart and blood vessels can leave a returning astronaut
light-headed or unable to stand, a condition called orthostatic intolerance [@nasa_cvhealth]. More than 60 % of
astronauts can be affected by it if no countermeasures are used, and women are more susceptible than men
[@nasa_cvl]. Graded compression garments and fluid-loading protocols are among the countermeasures NASA has developed [@nasa_cvl].

Canadian research has added a second concern. The Canadian Space Agency's Vascular series of experiments found that
during a six-month mission an astronaut's cardiovascular system can age by up to 10 or 20 years, and the series has
gone on to study changes such as arterial stiffness [@csa_vascular]. Exercise in space is an efficient way to
maintain most kinds of cardiovascular fitness [@nasa_cvhealth], but it does not prevent every change: aerobic
capacity still falls after long missions [@strock2024].

## One astronaut, one year

The longest studies show how these effects fit together. In NASA's Twins Study, one astronaut spent 340 days on the
ISS while his identical twin stayed on Earth as a control [@garrett2019]. Most of the many measures taken either
stayed stable or returned to near their preflight levels within six months of landing, including average telomere
length, overall gene expression and the gut microbiome; but an increased number of short telomeres, the disruption
of some genes and a decline in some cognitive measures persisted [@garrett2019]. The authors concluded that human
health can be mostly sustained over a 340-day mission, while stressing that a single subject cannot show whether any
one change was caused by spaceflight [@garrett2019]. The Twins Study is therefore best read as a map of what to look
for in future crews, not as a measured rate for all astronauts.

## Rules: matching the countermeasure to the problem

| Problem | Main cause | Main countermeasure | Status on six-month missions |
|---|---|---|---|
| Bone loss | No weight on the skeleton | Heavy resistance exercise (ARED), enough energy and vitamin D; possibly bisphosphonates | Bone maintained in most regions with ARED and good nutrition |
| Muscle and aerobic loss | Muscles not used against gravity | Treadmill, cycle and resistance exercise, about two hours a day | Losses reduced, but still about 10 to 15 % |
| Fluid shift and SANS | Fluid moves towards the head | Under study: lower body negative pressure, thigh cuffs | Not yet prevented; about 70 % show eye swelling |
| Orthostatic intolerance | Lower blood volume and some atrophy | Compression garments, fluid loading | Managed with countermeasures |
| Stiffer arteries | Not fully known | Exercise | Under study |

Table: The main effects of microgravity on the body and how crews counter them. Source: [@nasa_bonerisk; @smith2012; @strock2024; @nasa_exercise; @nasa_sansrisk; @nasa_cvl; @nasa_cvhealth; @csa_vascular].

In short: a problem caused by missing load (bone, muscle) is countered by putting load back with exercise; a problem
caused by fluid moving the wrong way (the eye, fainting on return) is countered by pulling fluid back down or by
restoring blood volume; and a problem that is not yet understood (SANS, stiffer arteries) is first **measured**,
which is the subject of the next section.

# Monitoring astronaut health

## On the ISS today

Health care in orbit starts on the ground. Before each mission astronauts undergo a series of medical tests to set a
preflight baseline, NASA flight surgeons monitor each crew member's health throughout the mission, and the station
carries a pharmacy and a set of medical equipment [@nasa_healthfaq]. All astronauts receive medical training and are
in regular contact with a team of doctors, and blood and urine samples taken before, during and after missions are
analysed to study how their bodies respond [@nasa_healthfaq]. Behavioural health is part of the same system: NASA's
behavioural health team provides individually tailored psychological support [@nasa_healthfaq].

Bone is measured with scans before and after flight, which also show how well resistive exercise is protecting it
[@nasa_bonerisk]. The heart, blood vessels and eyes are measured in flight. NASA's Cardiovascular and Vision
Laboratory uses ultrasound to image the heart, blood vessels and skin thickness before, during and after
spaceflight, and optical coherence tomography (OCT) to image the eye [@nasa_cvl]. Astronauts have also imaged their
own retinas in orbit with a fundoscope [@nasa_sansrisk].

Ultrasound is a key imaging tool in orbit, and it is often used by crew members who are not doctors. NASA's Advanced
Diagnostic Ultrasound in Microgravity (ADUM) team adapted ultrasound for spaceflight and showed that crew members
without medical training can collect good-quality images when a remote expert gives them the right instructions
[@esa_adum]. The same remote-guidance methods have since been used in remote places on Earth [@esa_adum].

## A Canadian contribution: monitoring without interruption

Many measurements interrupt the crew's work: a blood-pressure cuff, a set of heart electrodes, a finger clip for
blood oxygen. The Canadian Space Agency's Bio-Monitor combines these into a smart shirt, a headband and a tablet
application that record heart rate and the heart's electrical activity, blood pressure, breathing rate and volume,
skin temperature, blood oxygen and physical activity, and send the data to scientists on the ground
[@csa_biomonitor]. Because the garments can be worn during sleep and exercise, they allow health to be followed
around the clock instead of in brief sessions [@csa_biomonitor]. This kind of continuous, low-effort monitoring is
what longer missions will need.

## What longer missions will need

The ISS system works because Earth is close. Flight surgeons can talk to the crew regularly and an expert can guide
an ultrasound scan as it happens [@nasa_healthfaq; @esa_adum]. A Mars crew would not have these. With a
communication delay of up to 20 minutes each way and a mission of roughly three years [@nasa_distance], a question
to a doctor on Earth and its answer could take up to 40 minutes.

Three changes follow from that. First, the crew must make medical decisions themselves, with doctors on Earth
advising rather than directing. Second, monitoring must be continuous and automatic, in the manner of Bio-Monitor,
so that problems are noticed early. Third, the guidance that a remote expert now gives live must travel with the
crew: the ADUM work already shows that non-specialists can collect useful images when given the right direction
[@esa_adum].

## Rules: what to monitor, and how

1. **A change that builds slowly and can be measured on return** (bone density): measure before and after flight,
   and watch the countermeasures in between [@nasa_bonerisk].
2. **A change that may need action in flight** (the eye, blood flow in the neck veins): image it in orbit, with
   ultrasound, OCT or a fundoscope [@nasa_cvl; @nasa_sansrisk].
3. **A quantity that varies through the day** (heart rate, blood pressure, breathing, sleep): record it
   continuously with a wearable system such as Bio-Monitor [@csa_biomonitor].
4. **Anything needing expert judgement far from Earth**: give the crew the guidance in advance, because live
   guidance will not be available.

# Food in space

## How food is chosen and prepared

Food in space must be nutritious, but it must also be appetising, and it has to meet the limits of food safety,
storage space and preparation [@nasa_foodsys]. NASA's Space Food Systems Laboratory at the Johnson Space Center
produces freeze-dried foods and packages commercially available goods, while the Space Food Research Facility in
College Station, Texas, produces heat-stabilised foods in pouches [@nasa_foodsys]. New and reformulated foods are
tested in a sensory evaluation centre, where food scientists judge how acceptable they are and how long they keep
[@nasa_foodsys]. Crew members can add a few personal favourites to their standard menu choices for comfort while
away from home [@nasa_foodsys].

The ISS standard menu offers about 200 items, all pre-packaged, shelf-stable foods with a three-year shelf life
[@wu2025]. They fall into a few types according to how they are preserved:

| Type | How it is preserved | Example of use |
|---|---|---|
| Rehydratable (freeze-dried) | Water removed by freeze-drying; water is added in orbit | Main dishes, soups, drinks through a one-way valve |
| Thermostabilised | Heated in sealed pouches to kill microbes | Ready-to-eat main dishes, warmed before eating |
| Irradiated | Ionising radiation kills harmful microbes | Meat items, under special approval from the U.S. Food and Drug Administration |
| Intermediate moisture | Water content reduced so microbes cannot grow | Dried fruit, brownies |
| Natural form | Ready to eat as bought | Cookies, candy |
| Fresh produce | Not preserved; eaten soon after delivery | Fruit and vegetables delivered by cargo flights |

Table: Types of food in the ISS food system. Source: [@wu2025; @nasa_foodsys; @perchonok2010; @nasa_foodrisk2025].

Each method attacks what spoils food. Microbes need water and time; removing water (freeze-drying, intermediate
moisture) stops them growing, and killing them (heat or radiation) in a sealed package keeps the food safe for as
long as the package stays intact. Drinks are an example of design for weightlessness: their containers are sealed
with a one-way valve so that water can be injected in orbit [@nasa_foodsys].

## Keeping food safe

Food poisoning on a spacecraft could disable a crew, and the food-safety system now used across the food industry
was first developed for astronaut food. For the Gemini missions NASA and its partner Pillsbury tested the food they
produced, and for Apollo they changed the approach: they identified every point in production where a hazard could
enter, set procedures to remove or control each one, and monitored those points regularly [@nasa_haccp]. This became
the foundation of the Hazard Analysis and Critical Control Point (HACCP) system, and HACCP-like rules now apply to
all food producers regulated by the U.S. Food and Drug Administration [@nasa_haccp].

## Nutrition and the limits of a packaged diet

A packaged diet can fail a crew in two ways. The first is nutrients lost in storage: some nutrients degrade the
longer food is stored, depending on storage conditions [@nasa_foodrisk2025]. The second is food that is not eaten.
If food is not acceptable, its nutrients do not matter, and crews often comment that they tire of the available
variety over a six-month mission [@nasa_foodrisk2025]. NASA's 2025 risk record notes that 25 % of crew members from
2000 to 2024 lost more than 5 % of their body mass in flight [@nasa_foodrisk2025]. Eating enough matters for every
system in section 3: the bone study described there found that bone was maintained when crew members both did
resistance exercise and took in enough energy and vitamin D [@smith2012].

## Shelf life for a Mars mission

The longest problem is time. A 2009 NASA study put Mars missions at up to 2.5 years and noted that food could be
sent ahead of the crew, so foods for Mars are expected to need a five-year shelf life [@perchonok2009]; NASA's more
recent estimate for the whole time away is roughly three years [@nasa_distance], which only strengthens the point.
Present space food degrades in quality and nutrition to unacceptable levels in two to three years [@cooper2018].
NASA's 2025 risk record lists safe, pre-packaged food with a five-year shelf life as a capability gap, and states
that food and nutrition remain a red risk for Mars [@nasa_foodrisk2025].

NASA's own summary of the way forward is a combination of pre-packaged shelf-stable food, fresh produce grown on
board, and possibly other technologies [@wu2025]. Fresh salad crops may be critical for acceptability on long
missions with no resupply of fresh food [@nasa_foodrisk2025]. That leads to plants.

## Rules: designing a food system for a mission

1. **Short mission, close to Earth** (days to months, regular cargo flights): use the pre-packaged ISS system and
   resupply it, with fresh food on cargo flights.
2. **Long mission with no resupply**: the food must last the whole mission plus any time it waits in advance, so
   choose foods by tested shelf life and expect some nutrient loss; five years is the target for Mars
   [@perchonok2009; @nasa_foodrisk2025].
3. **Any mission longer than a few months**: plan for variety, because food that is not eaten feeds no one
   [@nasa_foodrisk2025].
4. **Any food at all**: make it under a hazard-control system such as HACCP [@nasa_haccp].

# Growing plants in microgravity

## How plants sense gravity

On Earth, roots grow down and shoots grow up. This response, gravitropism, depends on gravity-sensing cells, in
which dense, starch-filled plastids called statoliths (amyloplasts) settle to the lowest side of each cell; the
classic starch-statolith hypothesis holds that their movement along the direction of gravity triggers the signal
that makes the organ bend [@morita2010]. In a root, gravity is sensed mainly in the root cap, where the statoliths
settle within its columella cells [@su2020]. In microgravity the statoliths have no lowest
side to settle on, so the plant loses this cue.

Plants in orbit are not lost, however. Arabidopsis grown on the ISS with a light source grew its roots away from the
light, in the opposite direction to its shoots, and its roots still showed the slanted "skewing" and wavy patterns
that had been thought to need gravity [@paul2012]. The spaceflight plants were smaller than comparable plants on the
ground [@paul2012]. Light and other cues can therefore stand in partly for gravity, which is what makes crops in
orbit possible.

## The ground method: clinostats

Before an experiment flies, a clinostat can give a first answer on the ground. A one-axis clinostat turns a sample
about an axis at right angles to gravity; the classical clinostat for plants turns slowly, at 1 to 10 revolutions
per minute [@herranz2013]. The sample still feels 1 g, but because its direction relative to the sample changes
continuously, the plant in principle receives no lasting direction from it [@herranz2013]. The idea is old: the
classical clinostat was introduced by Julius Sachs in 1879 [@herranz2013].

![The principle of a one-axis clinostat. Left: in a normal pot gravity always points the same way relative to the seedling. Right: on a clinostat turning slowly about a horizontal axis, gravity points a different way relative to the seedling at each moment, so it has no lasting direction. Source: drawn for this paper from the description in [@herranz2013].](figures/clinostat.png)

A clinostat has limits. Away from the axis of rotation, the turning itself produces centrifugal forces that come to
dominate over the averaging of gravity's direction, and for reasons such as this the authors of a review of these
devices recommend the term "simulated microgravity" for them and treat experiments in space as the final test of any
ground simulation [@herranz2013].

## Veggie: a garden on the ISS

NASA's Vegetable Production System, Veggie, was launched to the ISS in 2014 as a compact, low-mass, low-power plant
growth unit [@massa2016]. It has a light cap with red, blue and green LEDs, a transparent bellows that extends as
the plants grow, and a baseplate with a water reservoir called the root mat [@massa2016]. Seeds are planted in plant
pillows, small growing bags that sit on the root mat [@massa2016]; Veggie supplies water by passive wicking, and
runs on about 70 watts for its lights, fans and electronics [@veggie_fs]. Each plant pillow receives two or three
seeds as a hedge against germination failure [@veggie_fs].

The pillows solve a problem caused by weightlessness itself. Growing plants in microgravity is complicated by the
behaviour of fluids and the lack of convection [@veggie_fs]: water does not drain downwards and warm air does not
rise. The pillows spread water, nutrients and air around the roots in a healthy balance; without them the roots
would either drown in water or be surrounded by air, because fluids in space tend to form bubbles
[@nasa_growingplants]. Veggie's light glows magenta pink because plants use more red and blue light and reflect much
of the green [@nasa_growingplants].

The first test crop, VEG-01, was 'Outredgeous' red romaine lettuce [@massa2016]. The first harvest was grown for 33
days and returned to Earth frozen for analysis; a second lettuce crop was partly eaten by the crew, and a crop of
zinnias followed [@massa2016]. During VEG-01B the crew harvested half of the leaves from each plant to eat
[@veggie_fs]. NASA's 2020 fact sheet reports 15 different types of plant grown in Veggie, including eight leafy
greens that the crew ate [@veggie_fs]; among them are three types of lettuce, Chinese cabbage, mizuna mustard and
red Russian kale [@nasa_growingplants].

## What the lettuce showed

A detailed analysis of three Veggie lettuce crops (VEG-01A, VEG-01B and VEG-03A) compared them with ground controls
grown under the same conditions, started one to three days after each flight crop [@khodadad2020]. The space-grown
lettuce had bacterial counts of 2.14 to 4.86 log~10~ colony-forming units per gram and fungal counts of 2.3 to 4.3
log~10~ colony-forming units per gram, no harmful bacteria (*E. coli*, *Salmonella* or *Staphylococcus aureus*) were
found on the leaves, and the authors concluded that it was safe to eat [@khodadad2020]. Its elemental composition
did not differ significantly from the ground controls within each experiment, and its anthocyanins showed no
difference between the experiments [@khodadad2020]. Lettuce grown in orbit, then, was safe to eat and, in the
measures taken, similar to lettuce grown on Earth under the same conditions.

## The Advanced Plant Habitat

Veggie is simple and needs the crew's care. NASA's Advanced Plant Habitat (APH), launched in 2017, is the largest
fully automated plant growth research facility on the ISS and supports experiments lasting up to 135 days
[@nasa_aph]. It is a fully enclosed, closed-loop chamber lit by red, blue, green and white LEDs, with more than 180
sensors that send temperature, oxygen and moisture readings to the team at Kennedy Space Center [@aph_fs]. Its
experiments have included radishes and New Mexico Hatch green chile peppers [@nasa_aph].

| | Veggie | Advanced Plant Habitat |
|---|---|---|
| Launched | 2014 | 2017 |
| Control | Crew tends and waters the plants | Fully automated, monitored from the ground |
| Light | Red, blue and green LEDs | Red, blue, green and white LEDs |
| Watering | Passive wicking from the root mat into plant pillows | Porous clay substrate with controlled-release fertiliser |
| Crops grown | Lettuces, other leafy greens, zinnias | Radishes, chile peppers and research plants |

Table: The two main NASA plant growth systems on the ISS. Source: [@massa2016; @veggie_fs; @nasa_aph; @aph_fs].

## Can plants feed a crew?

Not yet. NASA's ground studies of crops for life support found that providing one person's food energy from plants
for a year needed a growing area of about 40 to 50 m² and about 90 kg of fertiliser [@monje2019]. A Veggie
experiment, by contrast, grows a single set of six plant pillows [@veggie_fs], so NASA's near-term aim is
"pick-and-eat" systems that supplement the crew's diet with fresh leafy greens [@monje2019]. Fresh crops add variety
to a packaged diet [@nasa_foodrisk2025], and the crew's care for them may also help morale; NASA notes anecdotal
evidence of psychological benefits [@veggie_fs].

## Rules: growing plants in space

1. **Water and air at the roots**: in microgravity they do not separate by themselves, so hold them in a
   substrate (a pillow or a porous clay) and move air with fans [@veggie_fs].
2. **Direction for the plant**: light gives roots and shoots a direction when gravity cannot [@paul2012].
3. **Whether the crop is safe**: test it as any food would be tested, and grow ground controls under the same
   conditions [@khodadad2020; @veggie_fs].
4. **What crops can do on a long mission**: supplement a packaged diet with fresh food; feeding a crew from plants
   alone needs tens of square metres per person [@monje2019].

# Spacesuits

## A spacecraft shaped like a person

A spacesuit for spacewalks is a miniature spacecraft shaped like a human body: it provides pressure, oxygen to
breathe, water to drink and protection from the environment outside [@nasa_suitbasics]. That environment is harsh.
Temperatures on a spacewalk can range from about −157 °C (−250 °F) in shadow to 121 °C (250 °F) in sunlight
[@nasa_suitbasics]. There is no air to breathe or to carry away heat, and the suit must also protect against space
dust [@nasa_suitbasics].

The suit worn outside the ISS is the Extravehicular Mobility Unit (EMU). It is pressurised to 29.6 kPa (4.3 psi) and
weighs about 145 kg (319 lb) in its ISS form, and it is made in three sizes of its hard parts to fit wearers from a
small woman to a large man [@nasa_emu_fs]. Its parts divide the spacecraft's jobs between them:

| Job | Part of the suit that does it |
|---|---|
| Hold pressure and protect | The pressure garment: up to 16 layers in its flexible parts, whose jobs range from keeping oxygen in to protecting from space dust |
| Supply oxygen | The backpack (life-support system), whose oxygen is both breathed and used to pressurise the suit |
| Remove carbon dioxide | A fan circulates oxygen through the suit and the backpack, where exhaled carbon dioxide is removed |
| Remove body heat | A cooling garment with about 91 m (300 ft) of tubing carrying chilled water, cooled in the backpack |
| Keep the hands warm | Gloves with heaters |
| Protect the head and eyes | A helmet that acts as a pressure bubble, with a protective visor outside it |
| Communicate and power the suit | A two-way radio and electrical power from the backpack |
| Drinking water | An in-suit drink bag |

Table: The jobs of a spacecraft and the parts of the EMU that do them. Source: [@nasa_suitbasics; @nasa_emu_fs].

Heat is a good example of the suit as a spacecraft. A working astronaut makes a great deal of heat, and in a vacuum
there is no air to carry it away. The cooling garment, a close-fitting layer with water tubes woven through it,
takes heat from the skin, and the backpack's chiller removes it from the water [@nasa_suitbasics]. The heated gloves
solve the opposite problem, keeping the fingers warm [@nasa_suitbasics].

## Pressure: the central trade-off

A suit could hold the same pressure as the cabin, but it would be very hard to move in. A pressurised suit behaves
like a balloon shaped like a person: every bend of an elbow or finger squeezes the gas inside, and the higher the
pressure, the stiffer the suit. The Apollo suits were therefore designed to the lowest reasonable pressure, 25.8 kPa
(3.75 psi), to give the best mobility and dexterity [@gernhardt_eva]. The EMU's 29.6 kPa (4.3 psi) is about the
inflation pressure of a basketball [@gernhardt_eva].

Low pressure has a cost: decompression sickness, or "the bends" [@ochmo_dcs]. At the ISS's historical cabin pressure
of 101 kPa (14.7 psi), nitrogen from the air dissolves in the blood and body tissues, and Henry's law states that
the amount of a gas dissolved in a liquid is proportional to the partial pressure of that gas above it [@ochmo_dcs]:

$$C = k\,P$$

where $C$ is the concentration of the dissolved gas, $k$ a constant for that gas and liquid, and $P$ the gas's
partial pressure. When the pressure around the body drops quickly to the suit's 29.6 kPa, the tissues hold more
nitrogen than the new pressure can keep dissolved, and the excess can form bubbles in the blood and tissues
[@ochmo_dcs]. The suit pressure is less than a third of the cabin's, which is why the drop is so large.

The answer is to remove the nitrogen first by breathing pure oxygen, called prebreathing. NASA's procedures have
included breathing 100 % oxygen in the suit at cabin pressure for 4 hours, a "campout" in which the crew spend the
night before a spacewalk in the airlock at 70.3 kPa (10.2 psi) with 26.5 % oxygen, and the in-suit light exercise
protocol, which uses mild exercise to speed up the removal of nitrogen [@ochmo_dcs]. NASA has never had a serious
(type II) case of decompression sickness in spaceflight [@ochmo_dcs], but the price is hours of crew time and oxygen
before every spacewalk. NASA is studying other cabin atmospheres that would shorten prebreathing [@ochmo_dcs].

![Pressures in the cabin, in the airlock during a 'campout' and in two spacesuits. A lower suit pressure makes a suit easier to move in but needs a longer oxygen prebreathe beforehand. Source: drawn for this paper from data in [@ochmo_dcs; @nasa_emu_fs; @gernhardt_eva].](figures/suit-pressures.png)

Mobility still has limits at the EMU's 29.6 kPa [@nasa_emu_fs; @gernhardt_eva]. In a survey of 22 spacewalking astronauts at NASA's
Johnson Space Center, 14 reported a shoulder injury related to spacewalks, and hand problems, chiefly loss of
fingernails, have been linked to moisture in the gloves [@gernhardt_eva]. The suit's rigid upper torso limits the
movement of the shoulder blade, which can pinch the shoulder's tendons in some arm positions [@gernhardt_eva].

## The next generation: suits for the Moon

The EMU was designed for work in orbit, where a crew member moves by hand and does not walk. A suit for the surface
of the Moon or Mars must let its wearer walk, kneel and pick things up in partial gravity, while carrying its own
mass. NASA chose Axiom Space to provide the suits for its first Artemis landing, and the first prototype, the AxEMU,
was shown in March 2023 [@nasa_axemu2023]. It builds on the data from NASA's own Exploration EMU (xEMU) design,
gives the range of motion needed to explore more of the lunar surface, and is to fit at least 90 % of the U.S. male
and female population [@nasa_axemu2023]. Axiom Space states that it is designed to withstand the full range of
temperatures at the lunar south pole, including at least two hours in the coldest permanently shadowed regions, and,
in January 2024, that it was to be tested at NASA's Neutral Buoyancy Laboratory and in thermal vacuum chambers in
2024 and 2025 [@axiom2024].

NASA's plans have since changed in a way that shows the trade-offs at work. In October 2026 NASA set Artemis III as
a 14-day crewed test flight in Earth orbit in 2027 and Artemis IV as the first Moon landing, in 2028
[@nasa_artemis2026]. At the same time it announced plans with Axiom Space for a second, lighter "Sortie" suit,
roughly half the weight of the larger suit, to allow the first moonwalks sooner, while the larger suit remains for
longer, more demanding missions [@nasa_artemis2026]. A lighter suit is easier to wear and to launch; a larger one
can carry more life support and protection for longer and harder work.

## Rules: the main design trade-offs of a spacesuit

1. **Pressure**: lower pressure gives more mobility and dexterity but needs a longer oxygen prebreathe; higher
   pressure shortens the prebreathe but makes the suit stiffer [@gernhardt_eva; @ochmo_dcs].
2. **Mass**: more life support, protection and adjustability add mass, which matters little in orbit but must be
   carried with every step on the Moon or Mars; hence a lighter suit for short first moonwalks and a larger one for
   longer work [@nasa_artemis2026].
3. **Protection against mobility**: more layers protect better against heat, cold and debris but add stiffness
   and bulk [@nasa_suitbasics].
4. **Fit**: a suit that fits a wide range of people, from a small woman to a large man, needs sizing and
   adjustment built in; a poor fit costs comfort and can injure shoulders and hands [@nasa_emu_fs; @nasa_axemu2023;
   @gernhardt_eva].
5. **Environment**: a suit is designed for one environment. One for orbit is built for work by hand in vacuum;
   one for the lunar south pole must also walk and survive the coldest shadowed regions [@axiom2024].

# Conclusion

This paper asked what microgravity does to the people, plants and equipment of a long mission, and how current
systems keep a crew healthy, fed and able to work outside.

Microgravity is continuous free fall, not an absence of gravity, and it removes the load that bodies and plants have
evolved to use. In people, bone density falls on average by 1 to 1.5 % per month, muscle strength and aerobic
fitness decline, about 2 litres of fluid move towards the head, most long-duration crew members show swelling at the
back of the eye, and returning crews may faint when they stand [@nasa_bonerisk; @strock2024; @nasa_cvl;
@nasa_sansrisk]. Daily exercise on machines designed to put load back on the body, adequate food and vitamin D, and
close monitoring now keep bone in most regions and hold muscle losses to about 10 to 15 % on six-month missions
[@smith2012; @strock2024]; the changes to the eye and arteries are not yet prevented. A packaged diet of about 200
shelf-stable foods feeds ISS crews, but a Mars mission needs food that lasts five years, which present food does not
[@wu2025; @cooper2018]. Plants lose their sense of down but can be grown with light, wicking water and moving air;
space-grown lettuce is safe and comparable to lettuce grown on Earth, though crops can so far only supplement a
diet. To work outside, a crew relies on a spacesuit that is a small spacecraft, whose low pressure buys mobility at
the cost of hours of prebreathing.

For six-month missions in low Earth orbit, these systems work. For a three-year mission to Mars, every one of them
must become lighter, longer-lasting and more independent of Earth.
