"""CO2 per flight and per seat-kilometre, for the worked example and table in Section 2 of Greener Aviation.

Method:  CO2 = 3.16 x fuel burned.  Per seat-km = CO2 / (seats x distance).
Data:
  - Fuel burned on a 500 nm (926 km) flight: ICAO Carbon Emissions Calculator Methodology, Version 3 (2010),
    Appendix C, rows "320" (Airbus A320) and "AT7" (ATR 72).
  - CO2 factor 3.16: Canadian Aviation Regulations, s. 1000.03 (Jet-A/Jet-A1); ICAO's 2010 methodology gives 3.157.
  - ICAO's table states no unit; it is read as kg of fuel (the paper's own assumption, Malcolm's decision).
  - Seats: Airbus (A320ceo typical two-class 140-170, maximum 180) and ATR (ATR 72-600: 72 seats at 29-inch pitch, up to 78 at 28-inch pitch).
Run from the paper's folder:  python3 figures/src/co2_calculator.py
(c) 2026 Malcolm Syme · mcsyme11@gmail.com
"""

CO2_PER_KG_FUEL = 3.16          # kg CO2 per kg of jet fuel burned
NM_TO_KM = 1.852                # exact, by definition

DISTANCE_NM = 500
AIRCRAFT = [
    # name, fuel burned on a 500 nm flight (ICAO table, read as kg), seats (typical layout), seats (maximum)
    ("ATR 72", 998.60, 72, 78),
    ("Airbus A320", 3660.61, 150, 180),
]


def co2_per_flight(fuel_kg):
    """kg of CO2 from burning fuel_kg of jet fuel."""
    return CO2_PER_KG_FUEL * fuel_kg


def grams_per_seat_km(co2_kg, seats, distance_km):
    """grams of CO2 per seat-kilometre."""
    return co2_kg * 1000 / (seats * distance_km)


def main():
    km = DISTANCE_NM * NM_TO_KM
    print(f"Flight distance: {DISTANCE_NM} nm = {km:.0f} km\n")
    print("| Aircraft | Fuel burned (kg) | CO2 per flight (t) | Seats | CO2 per seat-km (g) |")
    print("|---|---:|---:|---:|---:|")
    for name, fuel, typical, maximum in AIRCRAFT:
        co2 = co2_per_flight(fuel)
        hi = grams_per_seat_km(co2, typical, km)       # fewer seats -> more CO2 per seat
        lo = grams_per_seat_km(co2, maximum, km)
        print(f"| {name} | {fuel:,.0f} | {co2 / 1000:.2f} | {typical}–{maximum} | {lo:.0f}–{hi:.0f} |")
    print("\nExact values, before rounding:")
    for name, fuel, typical, maximum in AIRCRAFT:
        co2 = co2_per_flight(fuel)
        print(f"  {name}: CO2 = {co2:.1f} kg; "
              f"{grams_per_seat_km(co2, typical, km):.2f} g at {typical} seats, "
              f"{grams_per_seat_km(co2, maximum, km):.2f} g at {maximum} seats")
    a320 = co2_per_flight(3660.61)
    print(f"\nA 5% fuel saving on the A320 flight avoids {0.05 * a320:.0f} kg of CO2.")
    print(f"A 20% saving per seat lowers {grams_per_seat_km(a320, 150, km):.1f} g to "
          f"{0.8 * grams_per_seat_km(a320, 150, km):.1f} g per seat-km (150 seats).")


if __name__ == "__main__":
    main()
