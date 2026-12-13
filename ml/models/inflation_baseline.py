
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# STEP 1: Load inflation data
data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_dataset.csv"
)

# STEP 2: Select and prepare inflation observations
inflation = data[
    ["year", "inflation"]
].dropna().copy()

inflation = inflation.sort_values("year").reset_index(drop=True)

print("\nLOADED INFLATION DATA")
print("Number of observations:", len(inflation))
print(
    "Year coverage:",
    inflation["year"].min(),
    "-",
    inflation["year"].max()
)


# STEP 3: Define forecast period
forecast_years = inflation[
    inflation["year"] >= 2011
]["year"].tolist()

print("\nEXPANDING-WINDOW FORECAST SETTINGS")
print("First forecast year:", forecast_years[0])
print("Last forecast year:", forecast_years[-1])
print("Number of forecasts:", len(forecast_years))


# STEP 4: Generate expanding-window forecasts
predictions = []

for forecast_year in forecast_years:

    training_data = inflation[
        inflation["year"] < forecast_year
    ].copy()

    actual_row = inflation[
        inflation["year"] == forecast_year
    ]

    actual_inflation = actual_row["inflation"].iloc[0]

    previous_inflation = training_data[
        "inflation"
    ].iloc[-1]

    # Model 1: Historical Mean
    historical_mean_prediction = training_data[
        "inflation"
    ].mean()

    # Model 2: Naive Inflation
    naive_prediction = previous_inflation

    # Model 3: Linear Regression using previous-year inflation
    training_data["previous_inflation"] = (
        training_data["inflation"].shift(1)
    )

    regression_training_data = training_data.dropna().copy()

    X_train = regression_training_data[
        ["previous_inflation"]
    ]

    y_train = regression_training_data[
        "inflation"
    ]

    regression_model = LinearRegression()

    regression_model.fit(X_train, y_train)

    X_forecast = pd.DataFrame({
        "previous_inflation": [previous_inflation]
    })

    regression_prediction = regression_model.predict(
        X_forecast
    )[0]

    predictions.append({
        "year": forecast_year,
        "actual_inflation": actual_inflation,
        "historical_mean_prediction": historical_mean_prediction,
        "naive_prediction": naive_prediction,
        "regression_prediction": regression_prediction,
        "training_observations": len(training_data)
    })


# STEP 5: Convert predictions into a DataFrame
predictions_df = pd.DataFrame(predictions)

print("\nINFLATION FORECAST PREDICTIONS")

print(
    predictions_df.round(3).to_string(index=False)
)


# STEP 6: Evaluate forecasting models
model_columns = {
    "Historical Mean": "historical_mean_prediction",
    "Naive Inflation": "naive_prediction",
    "Linear Regression": "regression_prediction"
}

evaluation_results = []

for model_name, prediction_column in model_columns.items():

    actual = predictions_df["actual_inflation"]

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


# STEP 7: Display evaluation results
print("\nINFLATION BASELINE MODEL EVALUATION")

print(evaluation_df.round(4).to_string(index=False))

print("\nBEST MODEL")

print(
    evaluation_df.iloc[0]["model"],
    "with MAE of",
    round(evaluation_df.iloc[0]["mae"], 4)
)


# STEP 8: Save output files
predictions_df.to_csv(
    "ml/outputs/inflation_baseline_predictions.csv",
    index=False
)

evaluation_df.to_csv(
    "ml/outputs/inflation_baseline_evaluation.csv",
    index=False
)

print("\nSAVED OUTPUT FILES")
print("ml/outputs/inflation_baseline_predictions.csv")
print("ml/outputs/inflation_baseline_evaluation.csv")
