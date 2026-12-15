from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error

def train_recent_co2_model() -> Path:
    project_root = Path(__file__).resolve().parent.parent

    candidates = [
        project_root / "data" / "processed" / "co2.csv",
        project_root / "data" / "raw" / "co2-data.csv",
        project_root / "processed" / "co2.csv",
        project_root / "raw" / "co2-data.csv",
    ]
    data_path = next((p for p in candidates if p.exists()), None)
    if data_path is None:
        raise FileNotFoundError(
            f"CO2 file nahi mili. Checked: {[str(p) for p in candidates]}"
        )

    output_dir = project_root / "trained_models"
    output_dir.mkdir(parents=True, exist_ok=True)
    model_path = output_dir / "india_co2_recent_lr.joblib"

    df = pd.read_csv(data_path)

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

    # Train: 2000-2020 | Test: 2020-2026 (available up to 2025 in dataset)
    train_df = india_df[(india_df["year"] >= 2000) & (india_df["year"] <= 2020)]
    test_df = india_df[(india_df["year"] >= 2020) & (india_df["year"] <= 2026)]

    if train_df.empty or test_df.empty:
        raise ValueError("2000-2026 range ke liye sufficient rows nahi mili.")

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
        f"Baseline (2020 value) -> MAE: {mean_absolute_error(y_test, baseline_preds):.3f}, "
        f"R2: {r2_score(y_test, baseline_preds):.4f}"
    )
    print(
        f"LinearRegression      -> MAE: {mean_absolute_error(y_test, preds):.3f}, "
        f"RMSE: {root_mean_squared_error(y_test, preds):.3f}, "
        f"R2: {r2_score(y_test, preds):.4f}"
    )

    joblib.dump(model, model_path)
    loaded_model = joblib.load(model_path)

    future_years = pd.DataFrame({"year": [2026, 2050]})
    future_preds = loaded_model.predict(future_years)

    print(f"New model saved at: {model_path}")
    print(f"Predicted 2026 CO2: {future_preds[0]:.3f}")
    print(f"Predicted 2050 CO2: {future_preds[1]:.3f}")
    return model_path

def load_co2_model(model_path: Path | None = None):
    project_root = Path(__file__).resolve().parent.parent
    candidates = [
        model_path,
        project_root / "trained_models" / "india_co2_recent_lr.joblib",
        project_root / "trained_models" / "india_co2_linear_regression.joblib",
    ]
    chosen = next((p for p in candidates if p is not None and p.exists()), None)
    if chosen is None:
        return None
    return joblib.load(chosen)


def predict_co2_for_year(year: int, model=None) -> float | None:
    loaded = model if model is not None else load_co2_model()
    if loaded is None:
        return None
    pred = loaded.predict(pd.DataFrame({"year": [int(year)]}))[0]
    return float(pred)


if __name__ == "__main__":
    train_recent_co2_model()