
import pandas as pd
from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error


# STEP 1: Define file paths
BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "ml" / "outputs" / "exchange_rate_baseline_predictions.csv"
OUTPUT_DIR = BASE_DIR / "ml" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# STEP 2: Load forecast predictions
df = pd.read_csv(INPUT_FILE)

print("\nLOADED EXCHANGE RATE FORECAST PREDICTIONS")
print(f"Number of forecast observations: {len(df)}")


# STEP 3: Define the actual and predicted columns
actual_column = "actual_depreciation"

model_columns = {
    "Historical Mean": "historical_mean_prediction",
    "Naive Depreciation": "naive_prediction",
    "Linear Regression": "regression_prediction"
}


# STEP 4: Calculate forecast errors for each model
results = []

for model_name, prediction_column in model_columns.items():

    errors = df[prediction_column] - df[actual_column]

    mae = mean_absolute_error(
        df[actual_column],
        df[prediction_column]
    )

    rmse = mean_squared_error(
        df[actual_column],
        df[prediction_column]
    ) ** 0.5

    results.append({
        "model": model_name,
        "mean_error": errors.mean(),
        "mae": mae,
        "rmse": rmse,
        "maximum_absolute_error": errors.abs().max()
    })


# STEP 5: Display and save the error summary
error_summary = pd.DataFrame(results)

print("\nEXCHANGE RATE FORECAST ERROR SUMMARY")
print(error_summary.round(4).to_string(index=False))

error_summary.to_csv(
    OUTPUT_DIR / "exchange_rate_forecast_error_summary.csv",
    index=False
)


# STEP 6: Analyse Linear Regression forecast errors
df["regression_error"] = (
    df["regression_prediction"] - df[actual_column]
)

df["absolute_regression_error"] = (
    df["regression_error"].abs()
)

largest_errors = df.nlargest(
    5,
    "absolute_regression_error"
)

print("\nFIVE LARGEST LINEAR REGRESSION FORECAST ERRORS")

print(
    largest_errors[
        [
            "year",
            actual_column,
            "regression_prediction",
            "regression_error",
            "absolute_regression_error"
        ]
    ].round(4).to_string(index=False)
)

largest_errors.to_csv(
    OUTPUT_DIR / "exchange_rate_largest_forecast_errors.csv",
    index=False
)


# STEP 7: Identify major currency movements
df["large_currency_movement"] = (
    df[actual_column].abs() >= 20
)

large_movements = df[
    df["large_currency_movement"]
]

other_movements = df[
    ~df["large_currency_movement"]
]


# STEP 8: Compare model performance across the two groups
large_movement_mae = mean_absolute_error(
    large_movements[actual_column],
    large_movements["regression_prediction"]
)

other_movement_mae = mean_absolute_error(
    other_movements[actual_column],
    other_movements["regression_prediction"]
)

print("\nLINEAR REGRESSION PERFORMANCE DURING CURRENCY MOVEMENTS")

print(
    f"Major movements (absolute depreciation >= 20%): "
    f"{len(large_movements)}"
)

print(f"Other movements: {len(other_movements)}")

print(f"MAE during major movements: {large_movement_mae:.4f}")

print(f"MAE during other movements: {other_movement_mae:.4f}")


# STEP 9: Save movement analysis
movement_analysis = pd.DataFrame([
    {
        "period_type": "Major currency movements",
        "observations": len(large_movements),
        "mae": large_movement_mae
    },
    {
        "period_type": "Other currency movements",
        "observations": len(other_movements),
        "mae": other_movement_mae
    }
])

movement_analysis.to_csv(
    OUTPUT_DIR / "exchange_rate_movement_error_analysis.csv",
    index=False
)


# STEP 10: Confirm completion
print("\nEXCHANGE RATE FORECAST ERROR ANALYSIS COMPLETED")

print("\nOUTPUT FILES:")
print("1. exchange_rate_forecast_error_summary.csv")
print("2. exchange_rate_largest_forecast_errors.csv")
print("3. exchange_rate_movement_error_analysis.csv")
