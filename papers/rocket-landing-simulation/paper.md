# Introduction

A rocket coming down can be slowed in two ways: by the drag of a parachute, or by the thrust of a motor. The
earlier papers of this series showed how a hobby rocket is recovered under parachutes [@syme2026design] and how a
Falcon 9 first stage lands on its own engines, reaching zero speed at exactly zero height [@syme2026reusable;
@blackmore2017, p. 35]. Those papers describe the two methods; this one tests them in the same model, on the same
vehicle, to see what each asks of it.

This paper asks: **how do a parachute descent and a powered, propulsive landing compare when both are modelled in a
small simulation of the same rocket?** The vehicle is the Alpha I design of the first paper after its motor has
burned out [@syme2026design]. In the first case it descends under its drogue and main parachutes; in the second it
keeps its drogue but replaces the main parachute with an idealized landing motor. Section 2 describes the model,
sections 3 and 4 run the two cases, section 5 compares them, section 6 sets out what a one-dimensional model cannot
show, and section 7 answers the question.

::: key-findings
- Under parachutes the rocket lands at 4.38 m/s, 97.4 s after apogee, and the result hardly depends on when or how
  the parachute opens.
- A landing motor with twice the rocket's weight in thrust can bring it down at under 0.5 m/s using about 30 g of
  propellant, lighting only 11 m above the ground and burning for 1.4 s.
- The powered landing is very sensitive to timing: lighting 0.05 s early or late raises the touchdown speed to
  about 4 m/s, and 0.1 s to about 6 m/s, the landing limit.
- Lighting too early is as bad as too late: the rocket stops above the ground and then falls the rest of the way,
  which is why a real booster cannot simply hover and must time its burn exactly.
:::

# The model

The model follows the rocket straight down from apogee, so it has one degree of freedom: height. At each time step
of $\Delta t = 1$ ms it works out the forces, the acceleration and then the new speed and height, with the same
semi-implicit stepping method as the first paper [@syme2026design]:

$$m\,\dfrac{dv}{dt} = T - m\,g_0 + D, \qquad D = \dfrac{1}{2}\,\rho(h)\,v^2 \sum C_D A$$

where $v$ is the vertical speed (positive upward), $T$ the landing motor's thrust (zero when it is not firing), $g_0$
standard gravity, $D$ the drag of every parachute that is open, acting upward on a falling rocket, $\rho(h)$ the air
density at height $h$, and $C_D A$ each parachute's drag coefficient times its area [@glenn_termvel]. The speed and
height are updated as $v \leftarrow v + a\,\Delta t$ and $h \leftarrow h + v\,\Delta t$.

The inputs are those of the Alpha I design [@syme2026design]: a descent mass of 2.372 kg, a field 800 m above sea
level on a −5 °C day, an apogee of 1,002 m above ground level (AGL), a 0.46 m (18 in) drogue with $C_D = 0.75$ that
opens at apogee, and a 1.27 m (50 in) main parachute with $C_D = 1.5$ that opens at 244 m AGL.

For the powered case, the landing motor is an assumption of the model, not a real product. It gives a constant
thrust $T$, set as a multiple of the rocket's weight (its thrust-to-weight ratio), and uses propellant at the rate
$\dot{m} = T/(I_{sp}\,g_0)$ [@glenn_specimp], with a specific impulse of 218 s, that of the certified CTI I218
[@syme2026propellants]. The motor lights at a chosen moment and burns until the rocket stops; if it stops above
the ground, the motor is shut down and the rocket falls the rest of the way under its drogue, as a real booster
must when it stops too high [@blackmore2017, pp. 35–36].

**Rule for the ignition moment:** for each thrust, the model searches for the moment of ignition that brings the
rocket to rest exactly at the ground, by halving the interval between "too early" (stops above the ground) and "too
late" (lands moving) until the two meet.

The script that runs every case and draws every figure is kept with the paper's files, so that every number here can
be worked out again.

# Case 1: parachute descent

The rocket falls from apogee on its drogue, reaching its terminal speed of 18.0 m/s, the speed at which drag
balances weight, within a few seconds. It passes 244 m AGL 42.6 s after apogee, the main parachute opens, and the
rocket slows to its new terminal speed, touching down 97.4 s after apogee at **4.38 m/s**.

The first paper found 4.52 m/s for the main parachute alone by hand, and an OpenRocket simulation 4.46 m/s
[@syme2026design]. The difference is that this model keeps the drogue open below the main and adds its drag, the
reason the first paper gave as the most likely one for OpenRocket's lower figure. The landing speed hardly depends on when or how quickly the main opens, because the rocket settles to
the same terminal speed whatever its speed when the main opened.

# Case 2: powered landing

In the powered case the rocket keeps falling on its drogue, at 18.0 m/s, until the landing motor lights. Three motors
were tried, with thrust-to-weight ratios of 1.5, 2 and 3.

| Thrust-to-weight | Thrust | Lights at | Burn time | Propellant used | Touchdown speed |
|---|--:|--:|--:|--:|--:|
| 1.5 | 34.9 N | 17.5 m AGL | 2.34 s | 38.2 g | under 0.5 m/s |
| 2 | 46.5 N | 11.1 m AGL | 1.37 s | 29.8 g | under 0.5 m/s |
| 3 | 69.8 N | 6.5 m AGL | 0.76 s | 24.8 g | under 0.5 m/s |

Table: The powered landing with three landing motors, each lit at the moment that brings the rocket to rest at the ground. Source: calculated for this paper with the model of section 2.

The touchdown speed at the best ignition moment is under 0.5 m/s rather than exactly zero because ignition can only
happen at the start of a 1 ms step, and near the ground a single step changes the touchdown speed by a few tenths of
a metre per second (section 5).

**Check by hand.** With no drag during the burn, a motor of thrust-to-weight 2 decelerates the rocket at
$a = (T/W - 1)\,g_0 = 9.807$ m/s², so stopping from 18.0 m/s takes a height of
$h = v^2/(2a) = 18.0^2/(2 \times 9.807) = 16.5$ m and a time of $18.0/9.807 = 1.84$ s. The model lights lower, at
11.1 m, and burns for 1.37 s, because the drogue is still open: at 18.0 m/s its drag equals the rocket's weight, so
at the start of the burn the net deceleration is closer to $T/m = 2\,g_0$. The hand check gives the right size and
shows why the model's answer is smaller.

The table also shows a rule familiar from launch vehicles: **a weaker motor uses more propellant.** It must burn
longer to stop the rocket, and for every second it burns, part of its thrust only holds the rocket up against
gravity, the loss described in the first paper [@syme2026design]. The motor with a thrust-to-weight of 1.5 uses
38.2 g; the motor of 3 uses 24.8 g.

![Height against time (left) and descent speed against height (right) for the parachute descent and for the powered landing with a thrust-to-weight of 2. Under the main parachute the rocket slows at 244 m and then descends slowly; with the landing motor it keeps falling at the drogue's speed until 11 m above the ground and then stops within 1.4 s. Source: drawn for this paper from the model of section 2.](figures/descent-profiles.png)

# Comparison

## Speed, time and mass

The powered landing reaches the ground sooner, 56.9 s after apogee instead of 97.4 s, and far more gently, at under
0.5 m/s instead of 4.38 m/s. Because the rocket falls fast for most of the way, it would also drift less in a wind, which this model leaves out. The
mass is harder to compare. The motor with a thrust-to-weight of 2 burns 29.8 g of propellant, against 302 g for the
main parachute and its harness [@syme2026design]; but the model counts only propellant, not the case, nozzle and
igniter a real motor would need, and the empty case of the I218 alone weighs 350 g [@syme2026design]. The mass
advantage of a powered landing at this scale is therefore not established by this model.

## Sensitivity to errors

The parachute forgives errors; the landing motor does not. For the motor with a thrust-to-weight of 2, lighting
0.05 s early or late raises the touchdown speed from under 0.5 m/s to about 4.1 m/s (early) or 4.3 m/s (late), and
0.1 s to about 5.8 m/s or 6.1 m/s. The landing limit of 6 m/s (20 ft/s) [@nasa_numbers2023] is therefore met only
if the motor lights within about 0.1 s of the right moment.

| Error | T/W 1.5 | T/W 2 | T/W 3 |
|---|--:|--:|--:|
| Lit 0.1 s early | 5.8 m/s | 5.8 m/s | 5.8 m/s |
| Lit 0.05 s early | 4.1 m/s | 4.1 m/s | 4.1 m/s |
| Lit 0.05 s late | 3.1 m/s | 4.3 m/s | 6.1 m/s |
| Lit 0.1 s late | 4.4 m/s | 6.1 m/s | 8.7 m/s |
| Thrust 5 % low | 4.0 m/s | 4.0 m/s | 4.0 m/s |
| Thrust 5 % high | 5.2 m/s | 3.7 m/s | 2.7 m/s |

Table: Touchdown speed when the ignition time or the thrust is wrong. Source: calculated for this paper with the model of section 2.

![Touchdown speed against the error in the ignition time, for a landing motor with a thrust-to-weight of 2. The speed rises steeply on both sides of the right moment; it stays under the 6 m/s limit only within about 0.1 s. Source: drawn for this paper from the model of section 2; the landing limit from [@nasa_numbers2023].](figures/timing-error.png)

Two rules explain the pattern:

1. **Lighting early stops the rocket above the ground, and it then falls.** Lit $\Delta t$ seconds early, the rocket
   stops about $v\,\Delta t$ above the ground, where $v = 18.0$ m/s is its speed before ignition, and then falls
   that height under its drogue. For $\Delta t = 0.05$ s that is about 0.9 m, and a fall of 0.9 m from rest gives
   about $\sqrt{2 g_0 h} = \sqrt{2 \times 9.807 \times 0.9} = 4.2$ m/s. This is the same for every motor, which is
   why the "early" rows of the table are equal. A thrust that is too high does the same thing.
2. **Lighting late leaves speed unremoved, and a stronger motor makes it worse.** Lit $\Delta t$ seconds late, the
   rocket has about $v\,\Delta t$ less height in which to stop, so it reaches the ground still decelerating, and
   the speed left over grows with the deceleration: roughly as $\sqrt{2\,a\,v\,\Delta t}$, where $a$ is the net
   deceleration. A stronger motor decelerates harder, so the same error costs more: 0.05 s late gives 3.1 m/s with a
   thrust-to-weight of 1.5 but 6.1 m/s with 3.

These are the same difficulties that the first stage of a Falcon 9 faces at full scale: it must reach zero speed at
exactly zero height, and cannot simply hover, because hovering wastes propellant [@blackmore2017, p. 35]. A real
landing system solves this with guidance that measures height and speed and adjusts the thrust during the burn
[@blackmore2017, p. 39]; the constant-thrust motor of this model cannot, which is why its timing must be so exact.

# Limits of a one-dimensional model

The model is deliberately small, and leaves out several things that matter in a real landing:

- **Sideways motion.** It has no wind and no tilt. A real rocket drifts and can tip over on landing; a booster uses
  fins, engine steering and a sideways divert to land on a point [@syme2026reusable].
- **Parachute opening.** The main parachute opens instantly. A real canopy takes time and distance to inflate, which
  changes the speed at which it opens but not, by the argument of section 3, the landing speed.
- **Motor behaviour.** The landing motor gives a perfect, constant thrust from the moment it lights. A real motor
  takes time to build up thrust and varies from one firing to the next, which adds to the timing error of section 5.
- **Mass.** Only the propellant is counted; the motor's case, nozzle and igniter are not.

Each limit makes the powered landing look easier than it is, so the conclusion that it is far less forgiving than a
parachute is, if anything, conservative.

# Conclusion

In the same model of the same rocket, a parachute descent lands at 4.38 m/s, slowly and with little sensitivity to
how the parachute opens, while a powered landing with a motor of twice the rocket's weight in thrust can land at under
0.5 m/s, using about 30 g of propellant, in a burn of 1.4 s that starts 11 m above the ground. The powered landing
gives the softer, quicker touchdown, but it is far less forgiving: an ignition error of 0.1 s, early or late, brings
the touchdown speed to about 6 m/s, the landing limit. Lighting early is as harmful as lighting late, because the
rocket stops in the air and falls. Without guidance that measures and adjusts the burn, as a real booster has, the
parachute is the more reliable way to bring a small rocket home.
