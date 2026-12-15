import pandas as pd

def analyze_water(df, country="India"):

    df = df.copy()

    # Select country
    country_data = df[
        df["area"].str.strip().str.lower()
        == country.lower()
    ].copy()

    if country_data.empty:
        raise ValueError(f"{country} not found in water dataset.")

    country_data["year"] = pd.to_numeric(
        country_data["year"], errors="coerce"
    )

    country_data["value"] = pd.to_numeric(
        country_data["value"], errors="coerce"
    )

    # Remove rows without actual measurements
    country_data = country_data.dropna(
        subset=["year", "value"]
    )

    return country_data.sort_values(
        ["variable", "year"]
    )

def get_latest_water_summary(df):

    print("\nWATER RESOURCE SUMMARY")
    print("----------------------")

    # Latest available observation for each indicator
    latest = (
        df.sort_values("year")
        .groupby("variable", as_index=False)
        .tail(1)
        .sort_values("variable")
    )

    for _, row in latest.iterrows():

        print("\nIndicator:", row["variable"])
        print("Year:", int(row["year"]))
        print("Value:", row["value"])
        print("Unit:", row["unit"])

    return latest
