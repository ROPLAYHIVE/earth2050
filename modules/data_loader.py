import os
import pandas as pd
# Find project root automatically
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

def load_datasets():

    datasets = {}
    # CSV datasets
    csv_files = {
        "co2": "co2-data.csv",
        "energy": "energy-data.csv",
        "food_emissions":
            "greenhouse-gas-emissions-per-kilogram-of-food-product.csv",
        "food_water":
            "freshwater-withdrawals-per-kilogram-of-food-product.csv"
    }

    for name, filename in csv_files.items():

        path = os.path.join(RAW_DIR, filename)

        if not os.path.exists(path):
            raise FileNotFoundError(path)

        datasets[name] = pd.read_csv(path)

    # Population: column headings are on Excel row 3
    population_path = os.path.join(
    RAW_DIR, "Population.xls"
)

# Read without assigning column headings
    raw_population = pd.read_excel(
        population_path,
        header=None
    )

    # Automatically locate the actual header row
    header_row = None

    for index, row in raw_population.iterrows():

        values = row.astype(str).str.strip().tolist()

        if (
            "Country Name" in values
            and "Country Code" in values
        ):
            header_row = index
            break

    if header_row is None:
        raise ValueError(
            "Could not find population header row."
        )

    # Read again using the detected header
    datasets["population"] = pd.read_excel(
        population_path,
        header=header_row
    )

    print(
        "Population header detected at Excel row:",
        header_row + 1
    )


    # Waste: country-level information
    waste_path = os.path.join(
        RAW_DIR, "waste-data.xlsx"
    )

    datasets["waste"] = pd.read_excel(
        waste_path,
        sheet_name="Country dataset"
    )

    # Water: AQUASTAT data
    water_path = os.path.join(
        RAW_DIR, "water-data.xlsx"
    )

    datasets["water"] = pd.read_excel(
        water_path,
        sheet_name="Data"
    )

    print("\nAll seven datasets loaded successfully!")

    return datasets
