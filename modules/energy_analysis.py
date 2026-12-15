import pandas as pd
def analyze_energy(df, country="India"):

    df = df.copy()

    country_data = df[
        df["country"].str.strip().str.lower()
        == country.lower()
    ].copy()

    if country_data.empty:
        raise ValueError(f"{country} not found in energy dataset.")

    columns = [
        "country",
        "year",
        "electricity_generation",
        "renewables_share_elec",
        "fossil_share_elec",
        "carbon_intensity_elec",
        "primary_energy_consumption"
    ]

    available = [
        col for col in columns
        if col in country_data.columns
    ]

    result = country_data[available].copy()

    for col in available:
        if col != "country":
            result[col] = pd.to_numeric(
                result[col], errors="coerce"
            )

    return result.sort_values("year")


def get_latest_energy_summary(df):

    valid = df.dropna(
        subset=["electricity_generation"]
    )

    if valid.empty:
        return None

    latest = valid.iloc[-1]

    print("\nENERGY SUMMARY")
    print("--------------")

    print("Year:", int(latest["year"]))
    print("Electricity generation:",
          latest["electricity_generation"])

    for col in [
        "renewables_share_elec",
        "fossil_share_elec",
        "carbon_intensity_elec"
    ]:

        if col in latest.index and pd.notna(latest[col]):
            print(col, ":", latest[col])
    return latest
