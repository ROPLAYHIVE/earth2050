import pandas as pd

def analyze_carbon(df, country="India"):
    df = df.copy()
    # Select requested country
    country_data = df[
        df["country"].str.strip().str.lower()
        == country.lower()
    ].copy()
    if country_data.empty:
        raise ValueError(f"{country} not found in CO2 dataset.")
    # Select useful columns
    columns = [
        "country",
        "year",
        "co2",
        "co2_per_capita",
        "total_ghg"
    ]
    available = [
        col for col in columns
        if col in country_data.columns
    ]

    result = country_data[available].copy()
    # Convert numerical columns
    for col in available:
        if col not in ["country"]:
            result[col] = pd.to_numeric(
                result[col], errors="coerce"
            )

    result = result.sort_values("year")
    return result

def get_latest_carbon_summary(df):
    valid = df.dropna(subset=["co2"])
    if valid.empty:
        return None
    latest = valid.iloc[-1]

    print("\nCARBON EMISSION SUMMARY")
    print("-----------------------")

    print("Country:", latest["country"])
    print("Year:", int(latest["year"]))
    print("CO2 emissions:", latest["co2"])
    
    if pd.notna(latest.get("co2_per_capita")):
        print("CO2 per capita:", latest["co2_per_capita"])

    if pd.notna(latest.get("total_ghg")):
        print("Total GHG:", latest["total_ghg"])
    return latest
