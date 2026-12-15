from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error


def train_co2_model() -> None:
    # trainmodel.py is inside modules/, so .parent.parent is the project root
    project_root = Path(__file__).resolve().parent.parent

    # Check processed/co2.csv first, then raw/co2-data.csv
    candidates = [
        project_root / "data" / "processed" / "co2.csv",
        project_root / "data" / "raw" / "co2-data.csv",
        project_root / "processed" / "co2.csv",
        project_root / "raw" / "co2-data.csv",
        project_root / "data" / "co2.csv",
        project_root / "data" / "co2-data.csv",
    ]
    data_path = next((p for p in candidates if p.exists()), None)

    if data_path is None:
        found_csvs = sorted(project_root.rglob("*co2*.csv"))
        if found_csvs:
            data_path = found_csvs[0]

    if data_path is None:
        raise FileNotFoundError(
            f"CO2 file nahi mili. Checked: {[str(p) for p in candidates]}"
        )
    output_dir = project_root / "trained_models"
    output_dir.mkdir(parents=True, exist_ok=True)
    model_path = output_dir / "india_co2_linear_regression.joblib"

    df = pd.read_csv(data_path)

    # Filter India rows if country/iso_code columns are present
    if {"country", "iso_code"}.issubset(df.columns):
        india_df = df[(df["country"] == "India") & (df["iso_code"] == "IND")]
    elif "country" in df.columns:
        india_df = df[df["country"] == "India"]
    else:
        india_df = df

    india_df = (
        india_df[["year", "co2"]]
        .dropna()
        .sort_values("year")
        .reset_index(drop=True)
    )

    if len(india_df) < 5:
        raise ValueError(f"Bahut kam clean rows mili hain ({len(india_df)}). Columns check karo.")

    # Chronological 80/20 split: older years for train, recent years for test
    split_idx = int(len(india_df) * 0.8)
    train_df = india_df.iloc[:split_idx]
    test_df = india_df.iloc[split_idx:]

    X_train = train_df[["year"]]
    y_train = train_df["co2"]
    X_test = test_df[["year"]]
    y_test = test_df["co2"]

    baseline_preds = np.repeat(y_train.iloc[-1], len(y_test))
    model = LinearRegression()
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    print(f"Using dataset: {data_path}")
    print(f"Train years: {train_df['year'].min()}-{train_df['year'].max()} (n={len(train_df)})")
    print(f"Test years:  {test_df['year'].min()}-{test_df['year'].max()} (n={len(test_df)})")
    print("-" * 55)
    print(
        f"Baseline (last train yr) -> MAE: {mean_absolute_error(y_test, baseline_preds):.3f}, "
        f"R2: {r2_score(y_test, baseline_preds):.4f}"
    )
    print(
        f"LinearRegression         -> MAE: {mean_absolute_error(y_test, preds):.3f}, "
        f"RMSE: {root_mean_squared_error(y_test, preds):.3f}, "
        f"R2: {r2_score(y_test, preds):.4f}"
    )

    joblib.dump(model, model_path)
    loaded_model = joblib.load(model_path)
    pred_2050 = loaded_model.predict(pd.DataFrame({"year": [2050]}))[0]

    print(f"Model saved at: {model_path}")
    print(f"2050 CO2 prediction: {pred_2050:.3f}")

if __name__ == "__main__":
    train_co2_model()