
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# STEP 1: Load exchange-rate data
data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_dataset.csv"
)

print("\nLOADED EXCHANGE RATE DATA")


# STEP 2: Select and prepare exchange-rate observations
exchange_rate = data[
    ["year", "official_exchange_rate"]
].dropna().copy()

exchange_rate = exchange_rate.sort_values(
    "year"
).reset_index(drop=True)


# STEP 3: Calculate annual depreciation
exchange_rate["depreciation_pct"] = (
    exchange_rate["official_exchange_rate"].pct_change() * 100
)

exchange_rate = exchange_rate.dropna().reset_index(drop=True)

print("Number of observations:", len(exchange_rate))
print(
    "Year coverage:",
    exchange_rate["year"].min(),
    "-",
    exchange_rate["year"].max()
)


# STEP 4: Define forecast period
forecast_years = exchange_rate[
    exchange_rate["year"] >= 2011
]["year"].tolist()

print("\nEXPANDING-WINDOW FORECAST SETTINGS")
print("First forecast year:", forecast_years[0])
print("Last forecast year:", forecast_years[-1])
print("Number of forecasts:", len(forecast_years))


# STEP 5: Generate expanding-window forecasts
predictions = []

for forecast_year in forecast_years:

    training_data = exchange_rate[
        exchange_rate["year"] < forecast_year
    ].copy()

    actual_row = exchange_rate[
        exchange_rate["year"] == forecast_year
    ]

    actual_depreciation = actual_row[
        "depreciation_pct"
    ].iloc[0]

    previous_depreciation = training_data[
        "depreciation_pct"
    ].iloc[-1]

    # Model 1: Historical Mean
    historical_mean_prediction = training_data[
        "depreciation_pct"
    ].mean()

    # Model 2: Naive Depreciation
    naive_prediction = previous_depreciation

    # Model 3: Linear Regression
    training_data["previous_depreciation"] = (
        training_data["depreciation_pct"].shift(1)
    )

    regression_training_data = training_data.dropna().copy()

    X_train = regression_training_data[
        ["previous_depreciation"]
    ]

    y_train = regression_training_data[
        "depreciation_pct"
    ]

    regression_model = LinearRegression()

    regression_model.fit(X_train, y_train)

    X_forecast = pd.DataFrame({
        "previous_depreciation": [previous_depreciation]
    })

    regression_prediction = regression_model.predict(
        X_forecast
    )[0]

    predictions.append({
        "year": forecast_year,
        "actual_depreciation": actual_depreciation,
        "historical_mean_prediction": historical_mean_prediction,
        "naive_prediction": naive_prediction,
        "regression_prediction": regression_prediction,
        "training_observations": len(training_data)
    })


# STEP 6: Convert predictions into a DataFrame
predictions_df = pd.DataFrame(predictions)

print("\nEXCHANGE RATE DEPRECIATION FORECAST PREDICTIONS")

print(
    predictions_df.round(3).to_string(index=False)
)


# STEP 7: Evaluate forecasting models
model_columns = {
    "Historical Mean": "historical_mean_prediction",
    "Naive Depreciation": "naive_prediction",
    "Linear Regression": "regression_prediction"
}

evaluation_results = []

for model_name, prediction_column in model_columns.items():

    actual = predictions_df["actual_depreciation"]

    predicted = predictions_df[prediction_column]

    mae = mean_absolute_error(actual, predicted)

    rmse = mean_squared_error(
        actual,
        predicted
    ) ** 0.5

    mean_error = (predicted - actual).mean()

    evaluation_results.append({
        "model": model_name,
        "forecast_start_year": predictions_df["year"].min(),
        "forecast_end_year": predictions_df["year"].max(),
        "number_of_forecasts": len(predictions_df),
        "mean_error": mean_error,
        "mae": mae,
        "rmse": rmse
    })


evaluation_df = pd.DataFrame(evaluation_results)

evaluation_df = evaluation_df.sort_values(
    "mae"
).reset_index(drop=True)


# STEP 8: Display evaluation results
print("\nEXCHANGE RATE BASELINE MODEL EVALUATION")

print(evaluation_df.round(4).to_string(index=False))

print("\nBEST MODEL")

print(
    evaluation_df.iloc[0]["model"],
    "with MAE of",
    round(evaluation_df.iloc[0]["mae"], 4)
)


# STEP 9: Save output files
predictions_df.to_csv(
    "ml/outputs/exchange_rate_baseline_predictions.csv",
    index=False
)

evaluation_df.to_csv(
    "ml/outputs/exchange_rate_baseline_evaluation.csv",
    index=False
)

print("\nSAVED OUTPUT FILES")
print("ml/outputs/exchange_rate_baseline_predictions.csv")
print("ml/outputs/exchange_rate_baseline_evaluation.csv")
