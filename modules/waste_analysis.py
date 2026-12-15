







































































































































































































































































































































































































































































































































































































































































import pandas as pd


def analyze_waste(df, country="India"):
    # Select the requested country
    country_data = df[
        df["country_name"].astype(str).str.strip().str.lower()
        == country.lower()
    ].copy()

    if country_data.empty:
        print(f"No waste data found for {country}")
        return pd.DataFrame()

    # Actual column names from the dataset
    required_columns = [
        "country_name",
        "msw_generation_-_year_reported",
        "msw_generation_(t_y)",
        "msw_generation_(kg_capita_day)",
        "msw_generation_-_projected_2030_(t_y)",
        "msw_generation_-_projected_2040_(t_y)",
        "msw_generation_-_projected_2050_(t_y)",
        "composition_-_food__(%_weight_msw)",
        "composition_-_plastic_(%_weight_msw)",
        "treatment_-_recycling_(%_weight_msw_generated)",
        "treatment_-_open_dump_(%_weight_msw_generated)"
    ]

    available_columns = [
        col for col in required_columns if col in country_data.columns
    ]
        # Convert numeric columns from strings to numbers
    numeric_columns = [
        "msw_generation_(t_y)",
        "msw_generation_(kg_capita_day)",
        "msw_generation_-_projected_2030_(t_y)",
        "msw_generation_-_projected_2040_(t_y)",
        "msw_generation_-_projected_2050_(t_y)",
        "composition_-_food__(%_weight_msw)",
        "composition_-_plastic_(%_weight_msw)",
        "treatment_-_recycling_(%_weight_msw_generated)",
        "treatment_-_open_dump_(%_weight_msw_generated)"
    ]

    for col in numeric_columns:
        if col in country_data.columns:
            country_data[col] = pd.to_numeric(
                country_data[col], errors="coerce"
            )

    return country_data[available_columns]


def get_waste_summary(df, country="India"):
    data = analyze_waste(df, country)

    if data.empty:
        return

    row = data.iloc[0]

    print("\nWASTE GENERATION SUMMARY")
    print("------------------------")
    print("Country:", row["country_name"])
    print("Reported year:", row["msw_generation_-_year_reported"])

    print(
        "Waste generated:",
        round(row["msw_generation_(t_y)"] / 1_000_000, 2),
        "million tonnes"
    )

    print(
        "Waste per person per day:",
        round(row["msw_generation_(kg_capita_day)"], 3),
        "kg"
    )

    print("\nFUTURE WASTE PROJECTIONS")

    for year in [2030, 2040, 2050]:
        column = f"msw_generation_-_projected_{year}_(t_y)"

        if column in row.index and pd.notna(row[column]):
            print(
                f"{year}:",
                round(row[column] / 1_000_000, 2),
                "million tonnes"
            )

    print("\nWASTE COMPOSITION")

    print(
        "Food waste:",
        row["composition_-_food__(%_weight_msw)"] * 100,
        "%"
    )

    print(
        "Plastic waste:",
        row["composition_-_plastic_(%_weight_msw)"] * 100,
        "%"
    )

    print("\nWASTE TREATMENT")

    print(
        "Recycling:",
        row["treatment_-_recycling_(%_weight_msw_generated)"] * 100,
        "%"
    )

    print(
        "Open dumping:",
        row["treatment_-_open_dump_(%_weight_msw_generated)"] * 100,
        "%"
    )
