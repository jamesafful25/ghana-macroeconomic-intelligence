
from pathlib import Path

import numpy as np
import pandas as pd


# --------------------------------------------------
# STEP 1: DEFINE FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

INPUT_FILE = OUTPUT_DIR / "gdp_driver_rolling_predictions.csv"


# --------------------------------------------------
# STEP 2: LOAD ROLLING FORECAST RESULTS
# --------------------------------------------------

predictions = pd.read_csv(INPUT_FILE)

print("\nLOADED FORECAST PREDICTIONS")

print(f"Number of forecast observations: {len(predictions)}")


# --------------------------------------------------
# STEP 3: DEFINE THE MODELS
# --------------------------------------------------

model_columns = {
    "Historical Mean": "historical_mean_prediction",
    "Original Regression": "original_regression_prediction",
    "Transformed Regression": "transformed_regression_prediction",
}


# --------------------------------------------------
# STEP 4: CALCULATE FORECAST ERRORS
# --------------------------------------------------

error_records = []

for model_name, prediction_column in model_columns.items():

    for _, row in predictions.iterrows():

        actual = row["actual_gdp_growth"]

        predicted = row[prediction_column]

        forecast_error = actual - predicted

        absolute_error = abs(forecast_error)

        squared_error = forecast_error ** 2

        error_records.append({
            "year": int(row["year"]),
            "model": model_name,
            "actual_gdp_growth": actual,
            "predicted_gdp_growth": predicted,
            "forecast_error": forecast_error,
            "absolute_error": absolute_error,
            "squared_error": squared_error,
        })


errors = pd.DataFrame(error_records)


# --------------------------------------------------
# STEP 5: CALCULATE MODEL-LEVEL ERROR STATISTICS
# --------------------------------------------------

model_error_summary = (
    errors.groupby("model")
    .agg(
        mean_error=("forecast_error", "mean"),
        mae=("absolute_error", "mean"),
        mse=("squared_error", "mean"),
        maximum_absolute_error=("absolute_error", "max"),
    )
    .reset_index()
)

model_error_summary["rmse"] = np.sqrt(
    model_error_summary["mse"]
)

model_error_summary = model_error_summary.drop(
    columns=["mse"]
)

model_error_summary = model_error_summary.sort_values(
    "mae"
).reset_index(drop=True)


# --------------------------------------------------
# STEP 6: IDENTIFY THE BEST MODEL FOR EACH YEAR
# --------------------------------------------------

absolute_errors = errors.pivot(
    index="year",
    columns="model",
    values="absolute_error",
)

best_model_by_year = absolute_errors.idxmin(axis=1)

best_model_summary = (
    best_model_by_year.value_counts()
    .rename_axis("model")
    .reset_index(name="years_with_lowest_absolute_error")
)

best_model_summary["percentage_of_forecasts"] = (
    best_model_summary["years_with_lowest_absolute_error"]
    / len(best_model_by_year)
    * 100
)


# --------------------------------------------------
# STEP 7: IDENTIFY THE LARGEST FORECAST ERRORS
# --------------------------------------------------

largest_errors = errors.sort_values(
    "absolute_error",
    ascending=False
).groupby("model").head(5)

largest_errors = largest_errors.sort_values(
    ["model", "absolute_error"],
    ascending=[True, False]
).reset_index(drop=True)


# --------------------------------------------------
# STEP 8: INVESTIGATE LARGE GDP GROWTH CHANGES
# --------------------------------------------------

actual_growth = predictions[
    ["year", "actual_gdp_growth"]
].copy()

actual_growth["previous_year_growth"] = (
    actual_growth["actual_gdp_growth"].shift(1)
)

actual_growth["gdp_growth_change"] = (
    actual_growth["actual_gdp_growth"]
    - actual_growth["previous_year_growth"]
)

actual_growth["absolute_growth_change"] = (
    actual_growth["gdp_growth_change"].abs()
)

actual_growth["large_growth_change"] = (
    actual_growth["absolute_growth_change"] >= 3
)


# Merge growth changes with model errors.

errors_with_growth = errors.merge(
    actual_growth[
        [
            "year",
            "gdp_growth_change",
            "absolute_growth_change",
            "large_growth_change",
        ]
    ],
    on="year",
    how="left",
)


growth_regime_summary = (
    errors_with_growth.groupby(
        ["model", "large_growth_change"],
        dropna=False
    )
    .agg(
        forecast_count=("year", "count"),
        mean_absolute_error=("absolute_error", "mean"),
    )
    .reset_index()
)


# --------------------------------------------------
# STEP 9: SAVE ANALYSIS OUTPUTS
# --------------------------------------------------

error_file = OUTPUT_DIR / "gdp_driver_forecast_errors.csv"

summary_file = OUTPUT_DIR / "gdp_driver_forecast_error_summary.csv"

best_model_file = OUTPUT_DIR / "gdp_driver_best_model_by_year.csv"

largest_errors_file = OUTPUT_DIR / "gdp_driver_largest_forecast_errors.csv"

growth_change_file = OUTPUT_DIR / "gdp_driver_growth_change_analysis.csv"


errors.to_csv(error_file, index=False)

model_error_summary.to_csv(summary_file, index=False)

best_model_summary.to_csv(best_model_file, index=False)

largest_errors.to_csv(largest_errors_file, index=False)

growth_regime_summary.to_csv(growth_change_file, index=False)


# --------------------------------------------------
# STEP 10: DISPLAY RESULTS
# --------------------------------------------------

print("\nMODEL FORECAST ERROR SUMMARY")

print(
    model_error_summary.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}",
    )
)


print("\nBEST MODEL BY FORECAST YEAR")

print(
    best_model_summary.to_string(
        index=False,
        float_format=lambda value: f"{value:.2f}",
    )
)


print("\nFIVE LARGEST FORECAST ERRORS PER MODEL")

print(
    largest_errors[
        [
            "year",
            "model",
            "actual_gdp_growth",
            "predicted_gdp_growth",
            "forecast_error",
            "absolute_error",
        ]
    ].to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}",
    )
)


print("\nGDP GROWTH CHANGE ANALYSIS")

print(
    actual_growth.to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}",
    )
)


print("\nFORECAST ACCURACY BY GDP GROWTH CHANGE")

print(
    growth_regime_summary.to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}",
    )
)


print("\nSAVED OUTPUT FILES")

print(error_file)
print(summary_file)
print(best_model_file)
print(largest_errors_file)
print(growth_change_file)
