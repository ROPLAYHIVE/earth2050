def calculate_footprint(p):
    # India-specific transport emission factors
    # Private vehicles: kg CO2e per vehicle-km
    # Bus: kg CO2e per passenger-km
    transport_factors = {
        "car": 0.153,
        "public": 0.0152,
        "bike": 0.0356
    }
    transport_factor = transport_factors[p["public_transport"]]

    # India grid electricity factor, CEA Version 22.0
    # FY 2025-26: kg CO2 per kWh
    grid_electricity_factor = 0.675

    # Dataset-derived average factors for meat
    meat_emission_factor = 38.936
    meat_water_factor = 1684.82

    # Provisional waste factor: retain until disposal
    # method-specific data is integrated
    waste_factor = 0.1863

    # Annual environmental impacts
    transport = (
        p["travel_km_day"] * 365 * transport_factor
    )

    energy = (
        p["electricity_kwh_month"]
        * 12
        * grid_electricity_factor
    )
    annual_meat_consumption = p["meat_kg_week"] * 52

    food = annual_meat_consumption * meat_emission_factor

    food_water = annual_meat_consumption * meat_water_factor

    waste = p["waste_kg_week"] * 52 * waste_factor

    total_carbon = transport + energy + food + waste

    return {
        "transport_impact": transport,
        "energy_impact": energy,
        "food_impact": food,
        "waste_impact": waste,
        "annual_carbon_index": total_carbon,
        "annual_water_litres": p["water_l_day"] * 365,
        "annual_food_water_litres": food_water
    }
