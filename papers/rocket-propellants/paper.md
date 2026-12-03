# Introduction

Every rocket carries its own propellant: a fuel and an oxidizer that burn together to make hot gas, which leaves
through a nozzle and pushes the rocket forward. How the two are stored decides the kind of rocket motor. In a solid
motor they are mixed into one solid propellant [@glenn_engine]; in a liquid engine they are stored separately and
pumped to the engine [@glenn_engine]; and a hybrid motor is part solid and part liquid [@story2006, p. 2]. Each arrangement trades performance against simplicity, safety and control.

This paper asks: **how do solid, hybrid and liquid propellants compare, judged only by certified and published
performance data?** It answers at two scales. At the hobby scale it uses certified motors, whose performance data are
recorded by a certifying organization, and in particular two 54 mm reloads that fit the same motor case: the CTI
I218 and the CTI I165. At the launch-vehicle scale it uses engines whose performance their makers or NASA have
published. The paper covers what the propellants do, not how they are made: it gives no compositions and no
procedures.

Section 2 defines how performance is measured. Sections 3, 4 and 5 cover solid, hybrid and liquid propellants,
section 6 compares them side by side, section 7 discusses why each is used where it is, and section 8 answers the
question.

::: key-findings
- Specific impulse, the impulse delivered per unit weight of propellant, ranges from about 82 s for a black-powder
  model rocket motor to 452 s for a hydrogen-oxygen engine in vacuum in the data compared here.
- Two composite motors for the same case, with the same propellant mass, can behave very differently: the I165 gives
  4 % more impulse than the I218, but with 26 % less average thrust, enough to change which launch rail a rocket
  needs.
- Solid motors are simple and storable but cannot be shut down once lit; liquid engines can be throttled and shut
  down but need pumps or pressurized tanks; hybrids sit between them.
- No single propellant is best: the right choice depends on whether a vehicle needs simplicity, high thrust, high
  efficiency or control.
:::

# How propellant performance is measured

A motor's performance is described by a few numbers, each answering a different question. The rules below say
which to use when; the method behind them is worked through for one motor in an earlier paper of this series
[@syme2026design].

| Question | Measure | Formula |
|---|---|---|
| How much push does the motor give in all? | Total impulse, $I$ (N·s) | Area under the thrust curve, $I = \int F\,dt$ |
| How hard does it push? | Average thrust, $\bar{F}$ (N) | $\bar{F} = I / t_b$, with $t_b$ the burn time |
| How efficiently does it use its propellant? | Specific impulse, $I_{sp}$ (s) | $I_{sp} = I / (m_p\,g_0)$ |
| How fast does the exhaust leave? | Effective exhaust velocity, $v_e$ (m/s) | $v_e = I / m_p = I_{sp}\,g_0$ |

Table: The measures of a rocket motor's performance and when to use each. Source: definitions from [@glenn_specimp].

Here $m_p$ is the propellant mass and $g_0 = 9.807$ m/s² is standard gravity. Specific impulse is the most useful
single number for comparing propellants: because it is the thrust per unit weight flow of propellant
[@glenn_specimp], it does not depend on the size of the motor, and a motor with twice the propellant of the same
kind gives about twice the impulse but the same specific impulse. It is
quoted in seconds because the weight of propellant, $m_p g_0$, is divided into the impulse.

**Rule:** compare propellants by specific impulse; compare motors for a particular rocket by total impulse and
average thrust, because those decide how high it goes and how fast it leaves the launch rail.

Specific impulse also depends on the conditions. A rocket's thrust includes a pressure term,
$(p_e - p_0)\,A_e$, the difference between the pressure at the nozzle exit and the outside pressure times the exit
area [@glenn_specimp]; it grows as the outside pressure falls, so the same engine has a higher specific impulse in a
vacuum than at sea level. The values below say which condition they belong to wherever their sources do.

# Solid propellants

In a solid motor the fuel and oxidizer are already combined in the propellant grain. Solids are stable and easily
stored, and they need no turbopumps or complex propellant-feed systems; but once lit, a solid motor cannot be shut
down [@ksc1991]. Most of the certified hobby motors compared here are solids, certified by the National Association
of Rocketry (NAR), the Tripoli Rocketry Association (TRA) or the Canadian Association of Rocketry (CAR)
[@tc_c6; @tc_i218; @tc_i165].

## Black powder

Black powder is still used in small single-use model rocket motors. The Estes C6,
certified by the NAR, has a total impulse of 8.8 N·s from 11 g of propellant over a burn of 1.9 s [@tc_c6]. Its
specific impulse is therefore

$$I_{sp} = \dfrac{I}{m_p\,g_0} = \dfrac{8.8}{0.011 \times 9.807} = 82\ \text{s}$$

the lowest of the propellants compared here.

## Composite propellant: two motors in the same case

Composite propellants are often called APCP (ammonium perchlorate composite propellant). The Space Shuttle's
boosters used a composite propellant: an ammonium perchlorate oxidizer and a powdered-metal fuel, held together by a
polymer binder [@ksc1991]. Two certified reloads for the same 54 mm one-grain case show how much two
composite propellants can differ even with the same propellant mass.

| | CTI 491I218-14A | CTI 518I165-17A |
|---|--:|--:|
| Propellant | White Thunder | C-Star |
| Certification | TRA, April 25, 2009 | CAR, November 5, 2011 |
| Total impulse | 491.2 N·s | 512.2 N·s |
| Average thrust | 218.3 N | 162.6 N |
| Maximum thrust | 294.2 N | 190.5 N |
| Burn time | 2.3 s | 3.2 s |
| Propellant mass | 230 g | 230 g |
| Loaded mass | 580 g | 594 g |

Table: Certified data of two 54 mm reloads for the same motor case. Source: [@tc_i218; @tc_i165].

The I165's designation gives 518 N·s, the impulse of its simulator file, while its certified total impulse is
512.2 N·s [@tc_i165file]; the certified value is used here. With the same 230 g of propellant, the I218's specific
impulse is $491.2/(0.230 \times 9.807) = 218$ s and the I165's is $512.2/(0.230 \times 9.807) = 227$ s
[@tc_i218; @tc_i165]. The I165 uses its propellant about 4 % more efficiently, but it burns it more slowly: its
average thrust is 162.6 N against the I218's 218.3 N [@tc_i218; @tc_i165], 26 % less.

That difference matters more to a particular rocket than the gain in efficiency. In the Alpha I design of the
earlier paper, which weighs 2,022 g without a motor [@syme2026design], the two motors give these lift-off values,
using the quick check of rail-exit speed $v = \sqrt{2 a L_r}$ with $a = \bar{F}/m_0 - g_0$:

| | With the I218 | With the I165 |
|---|--:|--:|
| Lift-off mass, $m_0$ | 2.602 kg | 2.616 kg |
| Thrust-to-weight, $\bar{F}/(m_0 g_0)$ | 8.6 | 6.3 |
| Acceleration on the rail, $a$ | 74.1 m/s² | 52.3 m/s² |
| Rail-exit speed, 1.83 m (6 ft) rail | 16.5 m/s | 13.8 m/s |
| Rail-exit speed, 2.44 m (8 ft) rail | 19.0 m/s | 16.0 m/s |

Table: Lift-off values of the Alpha I design on each motor, by the quick check (constant average thrust, no drag). Source: calculated for this paper from the certified data [@tc_i218; @tc_i165] and the design's mass [@syme2026design].

Both motors meet a thrust-to-weight limit of 5, but on a 1.83 m rail only the I218 reaches the rail-exit speed of
52 ft/s (15.8 m/s) that NASA Student Launch requires [@nasa_sl2024]. With the I165 the rocket needs the longer
2.44 m rail. The quick check ignores the shape of the thrust curve, and the earlier paper found that the real curve
gave about 1 m/s more for the I218 [@syme2026design], so these values are a first estimate; but the comparison
between the two motors holds.

## Solid propellant at launch-vehicle scale

The Space Shuttle's solid rocket boosters, whose composite propellant is described above, had a specific impulse of
242 s at sea level and 268.6 s in a vacuum [@ksc1991]. These are higher than the hobby composites above,
but the two were measured with very different motors and nozzles, so the difference is not a property of the
propellant alone (section 7).

# Hybrid propellants

A hybrid motor is part solid and part liquid: in the motors NASA has tested at large scale, a solid fuel burns with
liquid or gaseous oxygen [@story2006, pp. 3, 14]. Hybrids combine the safety features of a liquid system (throttling,
shut-down and restart) with the cost and operational benefits of a solid [@story2006, p. 2], and they need only one
fluid system, which makes them less complex than a liquid engine that feeds two [@story2006, p. 3].

Certified hybrid motors exist for high-power hobby rockets. The Hypertek 440CC125J-J250, certified by the TRA, is
listed with a total impulse of 744.5 N·s, an average thrust of 250.0 N, a burn of 3.0 s and a propellant mass of
405 g [@tc_j250]. Its specific impulse is then

$$I_{sp} = \dfrac{744.5}{0.405 \times 9.807} = 187\ \text{s}$$

between black powder and the composite motors. ThrustCurve.org marks some of its listed values for this motor as
calculated rather than reported in the certification document [@tc_j250], so this figure is less certain than the
others in this paper. A hybrid also needs more parts than a solid of similar impulse: the J250 is 614 mm long and
weighs 1,292 g loaded [@tc_j250], against the I218's 153 mm and 580 g [@tc_i218].

# Liquid propellants

Liquid engines store fuel and oxidizer separately [@glenn_engine]. Their thrust can be stopped by turning off the
flow of fuel or oxidizer, which a solid motor cannot do [@glenn_engine], and liquid systems can also be throttled and
restarted [@story2006, p. 2]; but the pumps that move the propellants make them heavier and more complex
[@glenn_engine]. Two engines show the range.

**Liquid oxygen and kerosene.** The F-1, the first-stage engine of the Saturn V, burned liquid oxygen
and RP-1, a highly refined kerosene, with a specific impulse of 265 s [@biggs2009, p. 19]. Kerosene is dense and
can be stored at ordinary temperatures, but RP-1 delivers a specific impulse considerably less than that of
cryogenic fuels [@ksc1991].

**Liquid oxygen and liquid hydrogen.** The RS-25, the main engine of the Space Shuttle and now of NASA's Space Launch
System, burns liquid hydrogen and liquid oxygen with a specific impulse of 452.3 s in a vacuum, and can be throttled
between 67 % and 109 % of its rated power [@l3harris2024]. Hydrogen and oxygen give the highest efficiency of the
propellants compared here, but because both must be kept extremely cold they are difficult to store for long periods
[@ksc1991].

![Specific impulse of the propellants compared in this paper. The hobby motors' values are worked out from their certified total impulse and propellant mass; the launch-vehicle engines' values are as their sources state them, in a vacuum where marked (the F-1's source does not state the condition). Source: drawn for this paper from data in [@tc_c6; @tc_i218; @tc_i165; @tc_j250; @ksc1991; @biggs2009; @l3harris2024].](figures/specific-impulse.png)

# Comparison

| | Solid | Hybrid | Liquid |
|---|---|---|---|
| Specific impulse in the data compared | 82 s (black powder) to 269 s (Shuttle booster, vacuum) | 187 s (hobby motor) | 265 s (kerosene) to 452 s (hydrogen, vacuum) |
| Can it be shut down? | No | Yes | Yes |
| Can it be throttled? | No; the thrust curve is set by the grain | Yes | Yes (the RS-25: 67 % to 109 %) |
| Storage | Easy to handle; can sit for years | One fluid system | Kerosene storable; cryogenic propellants hard to store for long |
| Parts | Case, propellant, nozzle | Adds one fluid system | A fluid system for each propellant, with pumps |

Table: Solid, hybrid and liquid propellants compared on performance, control, storage and complexity. Source: [@ksc1991; @glenn_engine; @story2006; @l3harris2024] and the certified data in sections 3 and 4.

Three rules follow from the comparison:

1. **For the most efficiency,** a liquid engine, and above all hydrogen and oxygen, which gives the highest specific
   impulse in the data compared.
2. **For the most simplicity and the readiest storage,** a solid motor, which needs no turbopumps or propellant-feed
   system, but which cannot be stopped once lit.
3. **For control without the full complexity of a liquid engine,** a hybrid, which can be throttled, shut down and
   restarted with only one fluid system.

# Discussion

The comparison shows why the same rocket can use different propellants in different places. A launch vehicle that
needs the most efficiency from every kilogram uses liquid engines, and accepts their tanks and pumps; one that needs
a large, simple push at lift-off can add solid boosters, as the Space Shuttle did. A hobby rocket, which must be
simple, storable and safe to handle at a launch site, flies on certified solid motors or certified hybrids, whose
performance data are recorded by a certifying organization [@tc_c6; @tc_i218; @tc_j250].

The I218 and I165 also show a point that specific impulse alone hides. Two motors for the same case, with the same
propellant mass, can give almost the same impulse yet push very differently, because the propellant's burning rate
and the shape of the grain set the thrust curve. For a particular rocket, the thrust-to-weight ratio and the
rail-exit speed often decide the choice of motor before efficiency does.

The data have limits. The hobby motors' specific impulses come from their certification tests at ground level; the
launch-vehicle engines' values are for their own nozzles and conditions, and the F-1's source does not state which
condition its value belongs to. Comparisons across the two scales show the range, not a ranking of propellants
under identical conditions.

# Conclusion

Judged by certified and published data, liquid propellants give the highest efficiency, from 265 s for
kerosene to 452 s in a vacuum for hydrogen and oxygen, at the cost of tanks, valves and pumps. Solid propellants
range from 82 s for black powder to 269 s for the Shuttle's composite boosters in a vacuum; they are the simplest
and most storable, but cannot be shut down. Hybrids, at 187 s for the certified hobby motor compared, sit between
the two and can be stopped. For a particular rocket, though, the thrust curve matters as much as the propellant:
the I165 and I218 hold the same propellant mass, yet only one of them lets the Alpha I design leave a 1.83 m rail
fast enough.
