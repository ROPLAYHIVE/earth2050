import pandas as pd

def calculate_food_impact(food_df, weekly_consumption):

    food_df = food_df.copy()

    food_df["food_product"] = (
        food_df["food_product"].str.strip()
    )

    results = []

    for product, quantity in weekly_consumption.items():

        # Find food product
        match = food_df[
            food_df["food_product"].str.lower()
            == product.strip().lower()
        ]

        if match.empty:
            print(f"Warning: {product} not found.")
            continue

        row = match.iloc[0]

        # Annual quantity
        annual_quantity = quantity * 52

        # Environmental impact
        annual_emissions = (
            annual_quantity *
            row["ghg_emissions_per_kg"]
        )

        annual_water = (
            annual_quantity *
            row["freshwater_withdrawals_per_kg"]
        )

        results.append({
            "food_product": product,
            "weekly_quantity_kg": quantity,
            "annual_quantity_kg": annual_quantity,
            "annual_emissions": annual_emissions,
            "annual_water_withdrawals": annual_water
        })

    result_df = pd.DataFrame(results)

    if result_df.empty:
        print("No matching food products found.")
        return result_df

    print("\nFOOD ENVIRONMENTAL IMPACT")
    print("-------------------------")

    print(result_df.to_string(index=False))

    print("\nTOTAL ANNUAL IMPACT")

    print(
        "GHG emissions:",
        result_df["annual_emissions"].sum()
    )

    print(
        "Water withdrawals:",
        result_df["annual_water_withdrawals"].sum()
    )

    return result_df
