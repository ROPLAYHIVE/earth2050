import os
import re
import pandas as pd

def get_project_root():

    return os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

def clean_dataset(df):

    df = df.copy()

    # Standardize column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("/", "_", regex=False)
    )

    # Remove exact duplicate records
    df = df.drop_duplicates()
    return df

def preprocess_population(df):

    df = clean_dataset(df)

    # Identify year columns
    year_columns = [
        col for col in df.columns
        if re.fullmatch(r"\d{4}", col)
    ]

    if not year_columns:
        raise ValueError(
            "No year columns found in population dataset."
        )

    id_columns = [
        col for col in df.columns
        if col not in year_columns
    ]

    # Wide format to long format
    population = df.melt(
        id_vars=id_columns,
        value_vars=year_columns,
        var_name="year",
        value_name="population"
    )

    population["year"] = pd.to_numeric(
        population["year"],
        errors="coerce"
    )

    population["population"] = pd.to_numeric(
        population["population"],
        errors="coerce"
    )

    population = population.dropna(
        subset=["year", "population"]
    )
    return population

def preprocess_food(emissions, water):

    emissions = clean_dataset(emissions)
    water = clean_dataset(water)

    # Check matching columns
    required = {"entity", "year"}

    if not required.issubset(emissions.columns):
        raise ValueError("Invalid food emissions columns.")

    if not required.issubset(water.columns):
        raise ValueError("Invalid food water columns.")

    # Merge food datasets
    food = pd.merge(
        emissions,
        water,
        on=["entity", "year"],
        how="inner",
        validate="one_to_one"
    )

    food = food.rename(
        columns={
            "entity": "food_product",
            "greenhouse_gas_emissions_per_kilogram":
                "ghg_emissions_per_kg",
            "freshwater_withdrawals_per_kilogram":
                "freshwater_withdrawals_per_kg"
        }
    )

    return food


def preprocess_all(datasets):

    processed = {}

    # Country-level datasets
    processed["co2"] = clean_dataset(datasets["co2"])

    processed["energy"] = clean_dataset(datasets["energy"])

    processed["water"] = clean_dataset(datasets["water"])

    processed["waste"] = clean_dataset(datasets["waste"])

    # Population
    processed["population"] = preprocess_population(
        datasets["population"]
    )

    # Food
    processed["food"] = preprocess_food(
        datasets["food_emissions"],
        datasets["food_water"]
    )

    return processed


def save_processed_datasets(datasets):

    output_dir = os.path.join(
        get_project_root(),
        "data",
        "processed"
    )

    os.makedirs(output_dir, exist_ok=True)

    for name, df in datasets.items():

        path = os.path.join(
            output_dir,
            name + ".csv"
        )

        df.to_csv(path, index=False)

        print(
            f"Saved {name}.csv | Shape: {df.shape}"
        )
