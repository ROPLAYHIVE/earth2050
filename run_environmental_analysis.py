
import os
import pandas as pd

from modules.carbon_analysis import (
    analyze_carbon,
    get_latest_carbon_summary
)

from modules.energy_analysis import (
    analyze_energy,
    get_latest_energy_summary
)

from modules.water_analysis import (
    analyze_water,
    get_latest_water_summary
)

from modules.waste_analysis import (
    analyze_waste,
    get_waste_summary
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR, "outputs", "analysis"
)


def load_processed():

    datasets = {}

    names = [
        "co2",
        "energy",
        "food",
        "population",
        "water",
        "waste"
    ]

    for name in names:

        path = os.path.join(
            PROCESSED_DIR,
            name + ".csv"
        )

        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Processed dataset missing: {path}"
            )

        datasets[name] = pd.read_csv(path)

    return datasets


def main():

    print("=" * 65)
    print("EARTH 2050")
    print("ENVIRONMENTAL ANALYSIS ENGINE")
    print("=" * 65)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("\nLoading processed datasets...")

    datasets = load_processed()

    print("All processed datasets loaded!")

    # 1. Carbon analysis
    print("\n\n1. CARBON ANALYSIS")

    carbon = analyze_carbon(datasets["co2"], "India")

    get_latest_carbon_summary(carbon)

    carbon.to_csv(
        os.path.join(OUTPUT_DIR, "india_carbon_analysis.csv"),
        index=False
    )

    # 2. Energy analysis
    print("\n\n2. ENERGY ANALYSIS")

    energy = analyze_energy(datasets["energy"], "India")

    get_latest_energy_summary(energy)

    energy.to_csv(
        os.path.join(OUTPUT_DIR, "india_energy_analysis.csv"),
        index=False
    )

    # 3. Water analysis
    print("\n\n3. WATER ANALYSIS")

    water = analyze_water(datasets["water"], "India")

    water_summary = get_latest_water_summary(water)

    water.to_csv(
        os.path.join(OUTPUT_DIR, "india_water_analysis.csv"),
        index=False
    )

    water_summary.to_csv(
        os.path.join(OUTPUT_DIR, "india_water_latest.csv"),
        index=False
    )

    # 4. Waste analysis
    print("\n\n4. WASTE ANALYSIS")

    waste = analyze_waste(datasets["waste"], "India")

    get_waste_summary(waste)

    waste.to_csv(
        os.path.join(OUTPUT_DIR, "india_waste_analysis.csv"),
        index=False
    )

    # 5. Food reference dataset
    print("\n\n5. FOOD IMPACT DATA")

    food = datasets["food"]

    print("Available food products:")

    print(
        food["food_product"].tolist()
    )

    food.to_csv(
        os.path.join(OUTPUT_DIR, "food_impact_reference.csv"),
        index=False
    )

    print("\n" + "=" * 65)
    print("ENVIRONMENTAL ANALYSIS COMPLETED!")
    print("=" * 65)

    print("\nResults saved in:", OUTPUT_DIR)


if __name__ == "__main__":
    main()
