def ask_number(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                print(f"Please enter a value >= {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")

def ask_choice(prompt, choices):
    while True:
        value = input(prompt).strip().lower()
        if value in choices:
            return value
        print("Choose one of:", ", ".join(choices))

def get_user_profile():
    print("\nEnter your lifestyle choices.")
    print("These inputs are intentionally simple for the first MVP.\n")

    return {
        "travel_km_day": ask_number("Daily travel (km): "),
        "public_transport": ask_choice(
            "Main transport (car/public/bike): ", ["car", "public", "bike"]
        ),
        "electricity_kwh_month": ask_number("Monthly electricity (kWh): "),
        "renewable_energy": ask_choice(
            "Electricity source (renewable/mixed/nonrenewable): ",
            ["renewable", "mixed", "nonrenewable"]
        ),
        "water_l_day": ask_number("Daily water use (litres): "),
        "meat_kg_week": ask_number("Meat consumed per week (kg): "),
        "waste_kg_week": ask_number("Waste generated per week (kg): "),
    }

