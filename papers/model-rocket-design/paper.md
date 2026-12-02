# Introduction

A high-power rocket is designed before it is built, and most of that design is arithmetic. The designer starts
from a few requirements, chooses a certified motor, estimates the mass of every part, and then checks that the
rocket will leave its launch rail fast enough to fly straight, stay stable, survive the forces of flight and come
down slowly enough to be recovered. Much of this can now be done in simulation software such as OpenRocket
[@openrocket2023], which models the whole flight in small time steps. A simulation is only as good as the model
put into it, though, and an error in the model gives a confident wrong answer.

This paper asks one question: **can hand calculations from first principles predict a high-power rocket's flight
closely enough to check a computer simulation?** It answers it with a worked example, the Alpha I design: a
single-stage rocket 79.4 mm (3.13 in) in diameter and 1.49 m (58.5 in) long, with two-stage parachute recovery,
flown on a certified 54 mm I-class solid motor. Every step is calculated by hand from published methods, and the
results are then compared with an OpenRocket simulation of the same design.

Section 2 sets out the safety limits the design must meet. Section 3 gives the method as a set of rules: which
formula to use for which question. Section 4 works through the Alpha I design, section 5 describes the simulation,
and section 6 compares the two. Section 7 discusses what neither method can show, and section 8 answers the
question. The design has not yet flown, so the paper compares two predictions, not a prediction with a flight.

::: key-findings
- Hand calculations and the OpenRocket simulation agree within 1.8 % on all eight results compared: centre of
  pressure, static margin, rail-exit speed, top speed, apogee, time to apogee and both descent speeds.
- The design meets every limit set for it: a static margin of 1.38 calibres, a thrust-to-weight ratio of 8.6, a
  rail-exit speed of 17.5 m/s and a landing speed of 4.52 m/s.
- Gravity and drag take about 19 % of the speed the rocket equation promises, so the rocket equation alone is
  not enough to predict a flight.
- The largest uncertainty is the main parachute's drag coefficient, which no maker publishes: the landing limit
  is met only if it is at least 0.85, so it has to be measured before the first flight.
:::

# Requirements and safety limits

The design target is a subsonic flight to about 1,000 m (3,300 ft) above ground level (AGL) on a single
certified motor, with dual-deploy recovery: a small drogue parachute opens at the highest point (apogee) and a
large main parachute opens at 244 m (800 ft) AGL. Four limits decide whether the design is safe to build. They are
taken from published sources, and where the sources differ, the stricter value is used unless the reason is given.

| Check | Limit used | Source and note |
|---|---|---|
| Static margin with the motor loaded | 1.0 to 2.0 calibres | A rule of thumb among rocketeers [@niskanen2013, p. 12]; NASA Student Launch asks for at least 2.0 for its own vehicles [@nasa_sl2024; @nasa_numbers2023] |
| Thrust-to-weight ratio at lift-off | at least 5 | NASA Student Launch requirement 2.15 [@nasa_sl2024]; the NAR code's minimum is 3 [@nar_hpr2012] |
| Speed leaving the launch rail | at least 15.8 m/s (52 ft/s) | NASA Student Launch requirement 2.17 [@nasa_sl2024]; the NAR code asks for rigid guidance until the rocket reaches a speed that ensures a stable flight [@nar_hpr2012] |
| Landing speed under the main parachute | at most 6 m/s (20 ft/s) | NASA Student Launch guidance [@nasa_numbers2023]; the landing energy must also stay under 102 J (75 ft·lbf) per section [@nasa_sl2024] |

Table: The safety limits the design must meet, and where they come from. Source: as cited in each row.

The static margin is the distance from the centre of gravity (CG) forward to the centre of pressure (CP), divided
by the body diameter, and is given in calibres. A rocket whose CP lies behind its CG is statically stable: when
it is disturbed, the aerodynamic forces turn it back into the airflow [@niskanen2013]. NASA Student Launch sets a
higher minimum of 2.0 for its competition vehicles and calls 3.0 or more over-stable [@nasa_numbers2023]; this
design follows the general rule of thumb.

# The method: which formula when

Each question in the design has one main formula. The rules below say which to use and when; the next section
uses each of them in turn.

| Question | Formula to use | When and why |
|---|---|---|
| What are the air's temperature, pressure, density and speed of sound? | Standard atmosphere: $T = T_s - L\,(h - h_s)$, $p = p_s (T/T_s)^{g_0/(R L)}$, $\rho = p/(R T)$, $a = \sqrt{\gamma R T}$ | At the launch site and at every height in flight; cold air is denser, so drag is higher [@coesa1976] |
| How much push does the motor give, and how efficiently? | Total impulse $I = \int F\,dt$; average thrust $I / t_b$; specific impulse $I_{sp} = I/(m_p g_0)$ | From the certified thrust curve only, never an estimate [@thrustcurve_i218; @glenn_specimp] |
| Will it leave the pad briskly? | Thrust-to-weight $F/(m g_0)$ | Average thrust against lift-off weight |
| Will the fins work as it leaves the rail? | Quick check $v = \sqrt{2 a L_r}$; exact answer by time steps | The quick check uses average thrust; the time-stepped answer uses the real curve |
| What is the best speed with no losses? | Rocket equation $\Delta v = v_e \ln(m_0/m_1)$ | An upper bound only; it ignores gravity and drag [@glenn_rocketeq] |
| How high and how fast will it really go? | Time-stepped flight: $m\,dv/dt = F - m g_0 - \frac{1}{2}\rho v^2 C_D A$ | The method for apogee, top speed and peak dynamic pressure |
| Will it fly straight? | Barrowman centre of pressure; static margin $(X_{CP}-X_{CG})/d$ | Subsonic flight at small angles of attack [@barrowman1967] |
| Can the fins flutter? | NACA TN 4197, equation 18 | At the height of top speed [@martin1958] |
| How fast will it come down? | Terminal velocity $v = \sqrt{2 m g_0 / (\rho C_D A)}$ | Each parachute, at the height where it is used [@glenn_termvel] |

Table: The design method as a set of rules: each question, its formula, and when to use it. Source: the methods cited in each row.

**Rule for checking:** use the quick formula for a first answer, the time-stepped or Barrowman method for the real
one, and the simulation to confirm both. When two answers differ by more than about 10 %, the reason must be
found before moving on.

# Worked example: Alpha I

## Configuration and mass

Alpha I has a phenolic airframe 79.4 mm (3.126 in) in outside diameter, a 336.6 mm (13.25 in) ogive nose cone,
three trapezoidal fins of 3.2 mm (1/8 in) glass-epoxy laminate (root chord 130 mm, tip chord 65 mm, span 70 mm,
leading-edge sweep 32.5 mm) ending flush with the aft end, and an electronics bay between a forward main-parachute
bay and an aft drogue bay. The masses below are estimates, made from catalogue masses and the dimensions of each
part; they will be replaced by weighed masses as the rocket is built.

| Item | Mass (g) | CG from the nose tip (mm) |
|---|--:|--:|
| Nose cone, bulkhead and eye bolt | 206 | 242 |
| Forward airframe (main bay) | 172 | 552 |
| Main parachute, 1.27 m (50 in), and its harness | 302 | 411 |
| Avionics bay structure | 534 | 867 |
| Altimeter, battery and switch | 80 | 867 |
| Drogue parachute, 0.46 m (18 in), its harness and anchor | 186 | 1,018 |
| Aft airframe, centring rings, retainer and rail buttons | 356 | 1,227 |
| Motor mount tube | 68 | 1,367 |
| Fins | 119 | 1,422 |
| **Rocket without the motor** | **2,022** | |
| Motor, loaded | 580 | 1,415 |
| **At lift-off** | **2,602** | **964.0** |
| **At burnout** (230 g of propellant used) | **2,372** | **920.3** |

Table: Mass table of the Alpha I design. Rows are rounded, so they add up to 2,023 g against the unrounded total of 2,022 g. Each CG is $\sum m_i x_i / \sum m_i$; grouped rows give the combined CG of their parts. Source: the design's mass estimates, calculated for this paper.

The reference area used for drag is the body's cross-section, $A = \pi d^2/4 = \pi (0.0794)^2/4 = 0.004\,95$ m².

![Side view of Alpha I to scale, with the centre of gravity (CG) and the centre of pressure (CP) at lift-off. The CP lies 110 mm behind the CG, a static margin of 1.38 calibres. Source: drawn for this paper from the design's geometry, with the CP by the Barrowman method [@barrowman1967].](figures/layout.png)

## Launch conditions

The design is checked for a cold day at a representative club field: 800 m (2,625 ft) above sea level (ASL),
−5 °C, no wind, and a 1.83 m (6 ft) rail. The pressure at the field is taken from the standard atmosphere
[@coesa1976], with sea-level temperature $T_0 = 288.15$ K and lapse rate $L = 0.0065$ K/m:

$$p_s = 101\,325 \left(1 - \dfrac{0.0065 \times 800}{288.15}\right)^{5.256} = 92\,076\ \text{Pa}$$

where the exponent is $g_0/(R L) = 9.807/(287.05 \times 0.0065) = 5.256$, with $g_0$ standard gravity and $R$ the
gas constant of dry air. With the day's temperature of $T_s = 268.15$ K, the density and the speed of sound are

$$\rho = \dfrac{p_s}{R\,T_s} = \dfrac{92\,076}{287.05 \times 268.15} = 1.196\ \text{kg/m}^3$$

$$a = \sqrt{\gamma R T_s} = \sqrt{1.4 \times 287.05 \times 268.15} = 328.3\ \text{m/s}$$

where $\gamma = 1.4$ is the ratio of specific heats of air. Above the field the temperature falls by $L$ per metre
and the pressure follows $p = p_s (T/T_s)^{5.256}$; the flight calculation uses this at every step.

## The motor

The motor is the Cesaroni Pro54 491I218-14A, a 54 mm reloadable solid motor certified by the Tripoli Rocketry
Association on April 25, 2009. Its certified data are: total impulse 491.2 N·s, average thrust 218.3 N, maximum
thrust 294.2 N, burn time 2.3 s, loaded mass 580 g, propellant mass 230 g, and size 54 × 153 mm
[@thrustcurve_i218]. The certified thrust curve, a list of 19 time and thrust points, is used for everything that
follows.

![The certified thrust curve of the CTI 491I218-14A. The shaded area is the total impulse, 492 N·s; the dashed line is the average thrust over the 2.25 s burn. Source: drawn for this paper from the certification simulator file published by ThrustCurve.org [@thrustcurve_i218].](figures/thrust-curve.png)

The total impulse is the area under the curve, added up one interval at a time with the trapezium rule:

$$I = \sum \dfrac{1}{2}\,(F_k + F_{k+1})\,(t_{k+1} - t_k) = 492.3\ \text{N·s}$$

within 0.2 % of the certified 491.2 N·s. Over the curve's burn time of $t_b = 2.252$ s the average thrust is
$I/t_b = 218.6$ N. The specific impulse (the impulse per unit weight of propellant) and the effective exhaust
velocity follow from the propellant mass $m_p$ [@glenn_specimp]:

$$I_{sp} = \dfrac{I}{m_p\,g_0} = \dfrac{492.3}{0.230 \times 9.807} = 218\ \text{s}, \qquad v_e = \dfrac{I}{m_p} = \dfrac{492.3}{0.230} = 2\,140\ \text{m/s}$$

The highest point in the curve file is 263.7 N, below the
294.2 N in the certification summary; the curve file, not the summary, drives the calculation.

## Lift-off and the launch rail

At lift-off the rocket weighs $W = m_0 g_0 = 2.602 \times 9.807 = 25.52$ N. The thrust-to-weight ratio is
$218.6/25.52 = 8.6$ on average, and $263.7/25.52 = 10.3$ at the curve's peak: well above the limit of 5.

The quick check of the rail-exit speed assumes constant average thrust and no drag. Over a rail of length
$L_r = 1.83$ m:

$$a = \dfrac{F}{m_0} - g_0 = \dfrac{218.6}{2.602} - 9.807 = 74.2\ \text{m/s}^2, \qquad v = \sqrt{2\,a\,L_r} = \sqrt{2 \times 74.2 \times 1.83} = 16.5\ \text{m/s}$$

The time-stepped calculation (next section),
which uses the real thrust curve, gives **17.5 m/s** after 0.24 s. It is higher because the motor's thrust in its
first half-second, about 250 N, is above its average. Both pass the limit of 15.8 m/s.

## The rocket equation against a time-stepped flight

The rocket equation gives the speed change a rocket would reach with no gravity and no air [@glenn_rocketeq]:

$$\Delta v = v_e \ln\dfrac{m_0}{m_1} = 2\,140 \times \ln\dfrac{2.602}{2.372} = 198.1\ \text{m/s}$$

where $m_0$ is the mass at lift-off and $m_1$ the mass at burnout.

The real flight is found by stepping Newton's second law forward in time. At each step of $\Delta t = 0.5$ ms:

$$m\,\dfrac{dv}{dt} = F(t) - m\,g_0 - \dfrac{1}{2}\,\rho(h)\,v^2\,C_D\,A$$

where $F(t)$ is read from the certified curve, the mass $m$ falls in proportion to the impulse delivered so far,
$\rho(h)$ comes from the standard atmosphere at the current height, and the drag coefficient is held constant at
$C_D = 0.50$, the method's main assumption. The speed and height are then updated: $v \leftarrow v + a\,\Delta t$
and $h \leftarrow h + v\,\Delta t$.

| Point in the flight | Time (s) | Height AGL (m) | Speed (m/s) |
|---|--:|--:|--:|
| Leaves the rail | 0.24 | 1.83 | 17.5 |
| Top speed | 2.18 | 194 | 162.4 (Mach 0.50) |
| Burnout | 2.25 | 205 | 161.3 |
| Apogee | 14.04 | 1,002 (3,287 ft) | 0 |

Table: The time-stepped flight of Alpha I with a constant drag coefficient of 0.50. Source: calculated for this paper.

At burnout the rocket is moving at 161.3 m/s, not the 198.1 m/s of the rocket equation: gravity and drag take
36.7 m/s, or 19 %, during the 2.25 s burn. The peak dynamic pressure, $q = \frac{1}{2} \rho v^2$, is 15.5 kPa
(2.2 psi), reached at top speed. With OpenRocket's own average drag coefficient for this airframe, 0.466, in place
of 0.50, the same method gives an apogee of 1,028 m.

![Height and speed against time in the time-stepped flight. The speed (dashed) peaks at burnout and falls to zero at apogee. Source: drawn for this paper from the calculation in this section.](figures/flight-profile.png)

## Stability by the Barrowman method

The Barrowman method finds the centre of pressure by adding up the normal-force slope $C_{N\alpha}$ of each part
of the rocket and the point where each acts [@barrowman1967]. The formulas below are in the form given in the
OpenRocket technical documentation [@niskanen2013]. For any nose cone, $C_{N\alpha,n} = 2$ at small angles of
attack [@niskanen2013, eq. 3.19], acting at

$$X_n = \dfrac{L_n A_b - V}{A_b}$$

where $L_n$ is the nose cone's length, $A_b$ its base area and $V$ its volume [@niskanen2013, eq. 3.28]. For
Alpha I's tangent ogive, $A_b = \pi (0.0397)^2 = 0.004\,95$ m² and, integrating the ogive's cross-section along
its length, $V = 892$ cm³, so $X_n = 0.3366 - 0.000\,892/0.004\,95 = 0.1564$ m: **156.4 mm** from the tip, or
$0.465\,L_n$. For $n$ fins [@niskanen2013, eqs. 3.40 and 3.56]:

$$C_{N\alpha,f} = K_{fb}\,\dfrac{4 n \left(s/d\right)^{2}}{1 + \sqrt{1 + \left(\dfrac{2 l_f}{C_r + C_t}\right)^{2}}}, \qquad K_{fb} = 1 + \dfrac{r}{s + r}$$

where $s$ is the fin span, $d$ and $r$ the body diameter and radius, $C_r$ and $C_t$ the root and tip chords,
$l_f$ the length of the fin's mid-chord line, and $K_{fb}$ the fin-body interference factor. For Alpha I,
$l_f = 70.0$ mm (the mid-chord line is square to the body), $K_{fb} = 1 + 39.7/109.7 = 1.362$, and

$$C_{N\alpha,f} = 1.362 \times \dfrac{12 \times (70/79.4)^{2}}{1 + \sqrt{1 + (140/195)^{2}}} = 5.693$$

The fins' force acts at [@niskanen2013, eq. 3.34]

$$X_f = X_r + \dfrac{X_s (C_r + 2 C_t)}{3 (C_r + C_t)} + \dfrac{1}{6}\left[(C_r + C_t) - \dfrac{C_r C_t}{C_r + C_t}\right] = 1\,356.6 + 14.4 + 25.3 = 1\,396.3\ \text{mm}$$

where $X_r$ is the distance from the nose tip to the fin root's leading edge and $X_s$ the leading-edge sweep. The
whole rocket's centre of pressure is the weighted average:

$$X_{CP} = \dfrac{2 \times 156.4 + 5.693 \times 1\,396.3}{2 + 5.693} = 1\,074.0\ \text{mm}$$

With the CG at 964.0 mm, the static margin at lift-off is $(1\,074.0 - 964.0)/79.4 = 1.385$, or 1.38 calibres
from the unrounded values (1,073.98 and 964.03 mm), inside
the limit of 1.0 to 2.0. As the propellant burns, the CG moves forward to 920.3 mm and the margin grows to 1.94
calibres, which makes the rocket more stable, not less.

## Fin flutter

At high speed a thin fin can twist and bend in step with the airflow and shake itself apart. Martin's summary of
flight and wind-tunnel experience gives a flutter boundary for thin surfaces [@martin1958, eq. 18]:

$$\left(\dfrac{V_f}{a}\right)^{2} = \dfrac{G_E}{\dfrac{39.3\,A^{3}}{(t/c)^{3}\,(A + 2)} \cdot \dfrac{\lambda + 1}{2} \cdot \dfrac{p}{p_0}}$$

where $V_f$ is the flutter speed, $a$ the local speed of sound, $G_E$ the fin's effective shear modulus in psi,
$A$ the aspect ratio of one fin ($s^2$ divided by its area), $t/c$ its thickness ratio, $\lambda$ its taper ratio
(tip chord over root chord), and $p/p_0$ the local pressure over standard sea-level pressure.

For Alpha I's fins, the area is $(0.130 + 0.065)/2 \times 0.070 = 0.006\,83$ m², so $A = 0.070^2/0.006\,83 = 0.718$;
$t/c = 3.175/130 = 0.0244$; and $\lambda = 0.50$. At the height of top speed, 194 m AGL, $p = 89\,827$ Pa and
$a = 327.5$ m/s. The denominator of the equation is then 244,000 psi. Rearranged, the equation gives the smallest
shear modulus that keeps the fins below the flutter boundary at a given speed:

$$G_E = 244\,000 \times \left(\dfrac{162.4}{327.5}\right)^{2} = 60\,100\ \text{psi} = 0.41\ \text{GPa}$$

The fins therefore stay below Martin's boundary at the top speed of 162.4 m/s as long as the laminate's effective
shear modulus is above 0.41 GPa, and below it with a factor of two on speed if it is above
$0.414 \times 2^2 = 1.66$ GPa (the modulus goes with the square of the speed). Martin defines $G_E$ from the fin's
measured torsional stiffness [@martin1958], so the margin is confirmed by measuring the laminate rather than by
assuming a handbook value.

## Recovery

After burnout the rocket descends with the empty motor case, at $m = 2.372$ kg. Under a parachute at its steady
(terminal) speed, drag equals weight, $\frac{1}{2} \rho v^2 C_D A_c = m g_0$ [@glenn_termvel], so

$$v = \sqrt{\dfrac{2\,m\,g_0}{\rho\,C_D\,A_c}}$$

where $A_c$ is the canopy's area, $\pi D_c^2/4$ for a canopy of diameter $D_c$.

| Phase | Values | Speed |
|---|---|--:|
| Drogue, 0.46 m (18 in), $C_D = 0.75$ assumed, at 244 m AGL ($\rho = 1.166$ kg/m³) | $\sqrt{2 \times 2.372 \times 9.807/(1.166 \times 0.75 \times 0.1642)}$ | 18.0 m/s |
| Main, 1.27 m (50 in), $C_D = 1.5$, at the ground ($\rho = 1.196$ kg/m³) | $\sqrt{2 \times 2.372 \times 9.807/(1.196 \times 1.5 \times 1.267)}$ | **4.52 m/s** |
| Main if its $C_D$ were only 0.75 | same formula | 6.40 m/s |

Table: Descent speeds under each parachute. The main's drag coefficient of 1.5 is a design value: the canopy's maker publishes none. Source: calculated for this paper.

The descent takes $(1\,002 - 244)/18.0 = 42.1$ s on the drogue and $244/4.52 = 53.9$ s on the main, 96.0 s in
all. The landing energy is $\frac{1}{2} m v^2 = \frac{1}{2} \times 2.372 \times 4.52^2 = 24$ J for the whole
rocket, under the 102 J allowed for each section.

The landing speed depends strongly on the main parachute's drag coefficient. Setting $v = 6$ m/s and solving for
$C_D$ gives the smallest value that meets the limit: $C_D = 2 m g_0/(\rho A_c v^2) = 0.85$.

![Landing speed against the main parachute's drag coefficient. The limit of 6 m/s is met for any drag coefficient above 0.85; the design value of 1.5 lands at 4.52 m/s. Source: drawn for this paper from the terminal-velocity equation [@glenn_termvel].](figures/landing-speed.png)

# Simulation

The same design was built in OpenRocket 23.09 [@openrocket2023], with the same mass table, geometry, motor curve,
parachutes and launch conditions. OpenRocket finds the centre of pressure by Barrowman's methods with extensions
for body lift and other fin shapes, estimates the drag of each part from its shape and surface at every speed, and
models the rocket as a rigid body that can turn as well as move [@niskanen2013]. It is therefore not an independent
theory, but it removes the hand method's two largest simplifications: a constant drag coefficient and a flight that
stays exactly vertical.

| Result | OpenRocket |
|---|--:|
| Centre of pressure (Mach 0.3) | 1,075.9 mm |
| Static margin at lift-off | 1.41 calibres |
| Rail-exit speed, 1.83 m (6 ft) rail | 17.6 m/s |
| Top speed | 162.5 m/s (Mach 0.50) |
| Apogee | 1,013 m (3,323 ft) AGL |
| Time to apogee | 14.2 s |
| Descent speed on the drogue | 18.0 m/s |
| Landing speed | 4.46 m/s |

Table: OpenRocket 23.09 results for Alpha I at −5 °C, 800 m ASL, no wind. Source: simulation run for this paper [@openrocket2023].

OpenRocket's rail-exit speed is the speed at the end of its first time step past the rail. Near the rail the
rocket gains about 75 m/s every second, so a step of about 0.01 s is worth up to about 0.75 m/s, and in this model
the figure moved by up to that much when a mass changed slightly. The hand method's 0.5 ms steps give a steadier
value.

# Hand calculation against simulation

| Result | Hand | OpenRocket | Difference |
|---|--:|--:|--:|
| Centre of pressure | 1,074.0 mm | 1,075.9 mm | −0.2 % |
| Static margin | 1.38 cal | 1.41 cal | −1.8 % |
| Rail-exit speed | 17.5 m/s | 17.6 m/s | −0.4 % |
| Top speed | 162.4 m/s | 162.5 m/s | −0.03 % |
| Apogee | 1,002 m | 1,013 m | −1.1 % |
| Time to apogee | 14.0 s | 14.2 s | −1.1 % |
| Drogue descent | 18.0 m/s | 18.0 m/s | 0.0 % |
| Landing speed | 4.52 m/s | 4.46 m/s | +1.4 % |

Table: Hand calculation against OpenRocket for the same design and conditions. Difference = (hand − OpenRocket) / OpenRocket. Source: sections 4 and 5 of this paper.

Every result agrees within 1.8 %, far inside the 10 % at which the checking rule calls for an explanation. The
differences have clear causes:

- **Apogee.** The hand method's drag coefficient of 0.50 is a little higher than OpenRocket's average of 0.466;
  with 0.466 the hand method gives 1,028 m. The two hand results bracket OpenRocket's 1,013 m.
- **Static margin.** OpenRocket gives its centre of pressure at Mach 0.3 with its extended form of Barrowman's
  methods [@niskanen2013]; its CP lies 1.9 mm further aft, worth 0.02 calibres at a diameter of
  79.4 mm, which is most of the difference.
- **Landing speed.** The hand method counts the main parachute's drag alone; the simulation also counts the drag of
  the drogue and the airframe hanging below it, which is the most likely reason it lands slightly slower.
- **Top speed and rail exit.** Both depend mostly on thrust and mass, which are the same in both models, so they
  agree almost exactly.

# Discussion and limits

The close agreement shows that the hand method is a good check on the simulation, and that the simulation model has
no gross input error. It does not show that either is right about the real rocket. Both share the same inputs,
and their errors are shared too:

- **Estimated masses.** Every mass is an estimate until the parts are weighed. A rocket 10 % heavier flies lower and
  leaves the rail slower; the mass table has to be replaced by weighed parts, and the CG checked by balancing the
  finished rocket.
- **Drag.** The constant drag coefficient of the hand method, and OpenRocket's estimate from shape and finish, are
  both models. Only a flight with an altimeter measures the real drag.
- **Parachute drag coefficient.** The design's largest uncertainty. The landing limit holds only if the main's drag
  coefficient is at least 0.85, and the value of 1.5 used is not published by the canopy's maker. A drop test of the canopy with a
  known weight, timed at steady speed, measures it directly with the same terminal-velocity equation.
- **Fin stiffness.** The flutter check needs the laminate's effective shear modulus, which is best measured on the
  fin material itself.
- **Stability rule.** The 1.0 to 2.0-calibre rule of thumb is not the only standard: NASA Student Launch asks for at
  least 2.0 [@nasa_sl2024]. A design for a programme with stricter rules would need larger fins or more nose weight.

A flight would turn this paper's comparison of two predictions into a test of both. The altimeter's record of
height against time gives the real apogee and, through the time-stepped equation run backwards, the real drag
coefficient; a future revision can add it.

# Conclusion

Hand calculations from first principles predicted the flight of the Alpha I design to within 1.8 % of an OpenRocket
simulation on every result compared, from the centre of pressure to the landing speed. That is close enough to check
the simulation: an input error large enough to matter, such as a misplaced mass or a wrong motor, would show up as a
difference of more than the 10 % the checking rule allows. The two methods share their inputs, so agreement shows
the model is consistent, not that it is correct; the estimated masses, the drag and above all the main parachute's
drag coefficient still have to be measured before the design's predictions can be trusted for flight.
