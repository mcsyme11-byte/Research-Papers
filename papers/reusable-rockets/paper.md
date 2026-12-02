# Introduction

For most of the history of spaceflight, a rocket stage was used once. It burned its propellant, separated, and
fell into the ocean or burned up on the way down. Recovering a stage so that it can fly again means slowing it from
high speed to a gentle touchdown, and doing so without adding so much mass that the rocket can no longer lift its
payload. Two ways of doing this have been used at full scale: parachutes, which let the air do the work, and
propulsive landing, in which the stage's own engines slow it to a stop.

This paper asks: **how does Falcon 9-style propulsive booster recovery work, and how does it compare with the
parachute recovery used in hobby rocketry and on earlier boosters?** Section 2 sets out what any recovery system has
to do. Section 3 covers parachute recovery, from a hobby rocket to the Space Shuttle's solid rocket boosters.
Section 4 follows a Falcon 9 first stage through its return, section 5 describes a recovery method that combines
parachutes with a mid-air catch, section 6 compares the methods, and section 7 answers the question.

::: key-findings
- Parachute recovery lets air drag remove the stage's energy. It is light and simple, but the stage lands where the
  wind takes it, and the Shuttle's boosters still struck the ocean at about 23 m/s (51 mph).
- Propulsive recovery uses the stage's own engines in three phases (a boostback burn, a controlled entry and a
  landing burn) and must reach zero speed at exactly zero height, because hovering wastes propellant.
- Propulsive landing gives far greater precision, with landing points required to fall within 10 m on a drone ship
  and 30 m on land, and lets the stage land dry and upright.
- The cost of propulsive recovery is propellant carried for landing instead of payload; the cost of parachute
  recovery is accuracy and, for a large stage, a hard landing at sea. Each fits a different vehicle.
:::

# What a recovery system has to do

A stage that has finished its burn is high and fast, so it carries both kinetic energy (from its speed) and
potential energy (from its height). To land it intact, a recovery system has to remove nearly all of that energy
and bring the stage to the ground at a speed its structure can survive. Two forces are available for the job: the
drag of the air and the thrust of the stage's own engines.

Two rules follow for choosing a method:

1. **Drag (parachutes)** removes energy without carrying propellant, so it costs little mass, but the stage drifts
   with the wind and lands at the parachute's terminal speed. Use it when mass matters more than where and how
   gently the stage lands.
2. **Thrust (propulsive landing)** removes energy by burning propellant, so every metre per second of speed removed
   costs propellant, by the rocket equation [@glenn_rocketeq], but the stage can be steered to a point and brought to
   rest. Use it when precision and a gentle touchdown matter, and the vehicle can afford the propellant.

The rocket equation, $\Delta v = v_e \ln(m_0/m_1)$, shows why the second method is costly: the mass a stage must
carry grows exponentially with the speed it must remove, at a rate set by its exhaust velocity $v_e$
[@glenn_rocketeq]. Its use in design is worked through in an earlier paper of this series [@syme2026design], and how
exhaust velocity depends on the propellant in another [@syme2026propellants].

# Parachute recovery

## In hobby rocketry

The National Association of Rocketry's safety code for high-power rockets requires a recovery system, such as a
parachute, so that every part of the rocket returns safely and undamaged [@nar_hpr2012]. A dual-deploy rocket opens a small drogue parachute at the top of its
flight, so that it falls quickly but stably, and a larger main parachute near the ground, so that it lands gently
and close to where it was launched. The method for sizing the parachutes, from the terminal-velocity equation, is
given in full in an earlier paper of this series, whose Alpha I design descends at 18.0 m/s on its drogue and lands
at 4.52 m/s on its main [@syme2026design]. The parachutes weigh a few hundred grams in a rocket of 2.4 kg
[@syme2026design], a small price for an undamaged landing.

## The Space Shuttle's solid rocket boosters

The same idea was used at a far larger scale on the Space Shuttle. Its two solid rocket boosters were recovered at
sea and, after each launch, cleaned, disassembled, refurbished and reused [@nasa_srb2006]. NASA's published
timeline shows the sequence [@nasa_srb2006]:

| Event | Time after lift-off | Altitude |
|---|--:|--:|
| Booster separation | 124 s | 156,000 ft (47.5 km) |
| Apogee | 196 s | 238,000 ft (72.5 km) |
| Nose cap separates; pilot chute | 349 s | 16,000 ft (4.88 km) |
| Drogue chute | 350 s | 15,530 ft (4.73 km) |
| Frustum separates; three main chutes | 371 s | 6,450 ft (1.97 km) |
| Splashdown; main chutes released | 414 s | sea level |

Table: Recovery sequence of a Space Shuttle solid rocket booster. Altitudes in kilometres converted for this paper. Source: [@nasa_srb2006].

![Altitude of a Space Shuttle solid rocket booster after separation, from NASA's event timeline; the right panel shows the parachute phase in detail. Points are NASA's events; the dashed lines only join them. Source: drawn for this paper from data in [@nasa_srb2006].](figures/srb-descent.png)

Even with three main parachutes, the boosters struck the water at about 51 mph (23 m/s) [@nasa_srb2006], five
times the landing speed of the hobby rocket above. The empty cases survived this and were recovered by two retrieval
ships [@nasa_srb2006]. The boosters of NASA's newer Space Launch System, derived from the Shuttle's, are instead
optimized for a single use [@nasa_slsbooster2022]: recovery is worth its cost only when the vehicle is designed for
it.

# Propulsive recovery: the Falcon 9 first stage

The Falcon 9's first stage is designed to survive atmospheric entry and be recovered [@spacex2025, sec. 1.5]. It
carries four grid fins near its top and four deployable landing legs at its base for this purpose
[@spacex2025, sec. 2.3]. Its nine Merlin engines can be throttled, from 190,000 lbf to 108,300 lbf each at sea
level, and restarted [@spacex2025, p. 9], which is what makes a powered landing possible.

![The phases of a Falcon 9 first stage's return, as a schematic (not to scale). Source: drawn for this paper from the description in [@blackmore2017] and [@spacex2025].](figures/booster-return.png)

The return has three phases [@blackmore2017, p. 37]; the burns at either end are the chances to correct the errors
the flight has built up:

1. **Boostback burn.** After stage separation, a burn sends the stage back toward its landing site. It is the first
   chance to reduce the spread of possible landing points left by the winds of the ascent.
2. **Atmospheric entry.** The grid fins, stowed for launch and deployed for entry, steer the stage within the
   atmosphere while winds and atmospheric uncertainty widen the spread again.
3. **Landing burn.** The last chance to correct the stage's path, including a sideways divert, before touchdown.

The landing burn is the hardest part. The stage has to reach zero speed at exactly zero altitude: too fast and it
crashes, too high and it must shut down and fall [@blackmore2017, pp. 35–36]. It cannot simply slow down and hover above
the pad, because throttling down to a hover is technically challenging and inefficient, and every second spent
hovering wastes propellant [@blackmore2017, p. 35]. The stage therefore lights its engines at the last moment that
still lets it stop, and the guidance computer solves the landing problem on board, in real time, with fast convex
optimization [@blackmore2017, p. 39].

The precision required is high: the spread of landing points must be 10 m or better for a landing on a drone ship
and 30 m or better for a landing at Cape Canaveral [@blackmore2017, p. 37]. The result has been routine reuse. SpaceX
first re-flew an orbital-class booster in 2017 and, by February 2025, had re-flown Falcon first stages more than
384 times [@spacex2025, sec. 1.3].

# Parachutes with a catch: Electron

Rocket Lab's Electron shows a third approach, between the two. Its first stage returns under a parachute
[@rocketlab2022]. On three earlier recovery missions it made a controlled splashdown in the ocean; on a mission
in May 2022, a helicopter met the descending stage at 6,500 ft (1.98 km) and caught its
parachute line with a hook on a long line [@rocketlab2022]. The pilot then felt different load characteristics from
those seen in testing and released the stage for a splashdown [@rocketlab2022]. The stated aim is to make Electron a reusable rocket, so as to launch
more often and at lower cost [@rocketlab2022].

# Comparison

| | Hobby dual-deploy | Shuttle booster | Electron first stage | Falcon 9 first stage |
|---|---|---|---|---|
| Method | Drogue and main parachutes | Pilot, drogue and three main parachutes | Parachute; helicopter catch tried | Engines, grid fins and legs |
| Lands on | Ground near the pad | Ocean | Ocean, or caught in the air | Landing zone or drone ship |
| Touchdown speed | 4.5 m/s (Alpha I design) | About 23 m/s | Not published | Zero, by design |
| Precision | Drifts with the wind | Drifts with the wind | Drifts; the helicopter must meet it | 10 m (ship) to 30 m (land) |
| Mass cost | Parachutes | Parachutes; recovery ships at sea | Parachute and capture line | Landing propellant, fins and legs |
| Sources | [@syme2026design] | [@nasa_srb2006] | [@rocketlab2022] | [@blackmore2017; @spacex2025] |

Table: Recovery methods compared. Source: as listed in the last row.

The comparison follows the rules of section 2. Parachutes are the cheapest in mass, which suits a hobby rocket, but the stage drifts and lands at the parachute's speed, in the ocean for a large booster. Propulsive
landing turns the problem around: it spends propellant, and so payload, to buy precision and a dry, upright,
stationary touchdown; SpaceX modified the stage's thermal protection to support rapid recovery and refurbishment
[@spacex2025, sec. 2.1]. Electron's helicopter catch aims at the
benefits of the second method at the mass cost of the first, at the price of a demanding operation in the air.

Scale matters too. A 2.4 kg hobby rocket under a 1.27 m parachute lands slowly enough to fly again
[@syme2026design]; a full-size booster under three large parachutes still hits the water at about 23 m/s
[@nasa_srb2006].

# Conclusion

A Falcon 9 first stage is recovered by its own engines: a boostback burn turns it toward the landing site, grid fins
steer it through the atmosphere, and a final landing burn brings it to zero speed at zero height, within 10 to 30 m
of its target. Parachute recovery, used on hobby rockets and on the Space Shuttle's boosters, removes the same
energy with air drag instead of propellant, so it costs far less mass, but the stage drifts with the wind and, at
full scale, still strikes the water at over 20 m/s. Propulsive landing is the better method when precision and a
gentle, dry touchdown are worth the propellant; parachutes remain the better method wherever mass is scarce and a
slow descent is enough, as it is for a hobby rocket.
