
import pandas as pd


# STEP 1: Load existing inflation forecasts
predictions = pd.read_csv(
    "ml/outputs/inflation_baseline_predictions.csv"
)

print("\nLOADED INFLATION FORECASTS")
print("Number of forecasts:", len(predictions))


# STEP 2: Calculate forecast errors
model_columns = {
    "Historical Mean": "historical_mean_prediction",
    "Naive Inflation": "naive_prediction",
    "Linear Regression": "regression_prediction"
}

error_results = []

for model_name, prediction_column in model_columns.items():

    actual = predictions["actual_inflation"]

    predicted = predictions[prediction_column]

    errors = predicted - actual

    error_results.append({
        "model": model_name,
        "mean_error": errors.mean(),
        "mae": errors.abs().mean(),
        "maximum_absolute_error": errors.abs().max(),
        "rmse": (errors.pow(2).mean()) ** 0.5
    })


error_summary = pd.DataFrame(error_results)

print("\nINFLATION FORECAST ERROR SUMMARY")

print(
    error_summary.sort_values("mae").round(4).to_string(index=False)
)


# STEP 3: Identify the largest errors from the Naive Inflation model
predictions["naive_error"] = (
    predictions["naive_prediction"]
    - predictions["actual_inflation"]
)

predictions["naive_absolute_error"] = (
    predictions["naive_error"].abs()
)

largest_errors = predictions.nlargest(
    5,
    "naive_absolute_error"
)[
    [
        "year",
        "actual_inflation",
        "naive_prediction",
        "naive_error",
        "naive_absolute_error"
    ]
]

print("\nFIVE LARGEST NAIVE MODEL FORECAST ERRORS")

print(largest_errors.round(3).to_string(index=False))


# STEP 4: Analyse years with large inflation changes
predictions["previous_year_inflation"] = (
    predictions["naive_prediction"]
)

predictions["inflation_change"] = (
    predictions["actual_inflation"]
    - predictions["previous_year_inflation"]
)

predictions["large_inflation_change"] = (
    predictions["inflation_change"].abs() >= 5
)

print("\nINFLATION CHANGE ANALYSIS")

print(
    predictions[
        [
            "year",
            "previous_year_inflation",
            "actual_inflation",
            "inflation_change",
            "naive_absolute_error",
            "large_inflation_change"
        ]
    ].round(3).to_string(index=False)
)


# STEP 5: Compare Naive model errors during large and smaller changes
large_change_errors = predictions[
    predictions["large_inflation_change"]
]

small_change_errors = predictions[
    ~predictions["large_inflation_change"]
]

print("\nNAIVE MODEL PERFORMANCE BY INFLATION CHANGE")

if len(large_change_errors) > 0:
    print(
        "Large inflation changes:",
        len(large_change_errors),
        "observations"
    )
    print(
        "MAE:",
        round(large_change_errors["naive_absolute_error"].mean(), 4)
    )
else:
    print("No large inflation changes identified.")

if len(small_change_errors) > 0:
    print(
        "\nSmaller inflation changes:",
        len(small_change_errors),
        "observations"
    )
    print(
        "MAE:",
        round(small_change_errors["naive_absolute_error"].mean(), 4)
    )
else:
    print("\nNo smaller inflation changes identified.")


# STEP 6: Save evaluation outputs
error_summary.to_csv(
    "ml/outputs/inflation_forecast_error_summary.csv",
    index=False
)

largest_errors.to_csv(
    "ml/outputs/inflation_largest_forecast_errors.csv",
    index=False
)

predictions.to_csv(
    "ml/outputs/inflation_forecast_error_analysis.csv",
    index=False
)

print("\nSAVED OUTPUT FILES")
print("ml/outputs/inflation_forecast_error_summary.csv")
print("ml/outputs/inflation_largest_forecast_errors.csv")
print("ml/outputs/inflation_forecast_error_analysis.csv")
