
from pathlib import Path

import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# STEP 1: Load the original and transformed datasets
original_data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_model_dataset.csv"
)

transformed_data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_transformed_dataset.csv"
)


# STEP 2: Define the predictors for each regression

original_features = [
    "inflation",
    "official_exchange_rate",
    "current_account_balance_pct_gdp",
    "government_net_lending_pct_gdp",
]

transformed_features = [
    "inflation",
    "exchange_rate_pct_change",
    "current_account_balance_change",
    "government_debt_change",
    "government_net_lending_change",
]

target = "gdp_growth"


# STEP 3: Split both datasets using the same years

original_train = original_data[
    original_data["year"] <= 2017
].copy()

original_test = original_data[
    original_data["year"] >= 2018
].copy()

transformed_train = transformed_data[
    transformed_data["year"] <= 2017
].copy()

transformed_test = transformed_data[
    transformed_data["year"] >= 2018
].copy()


# STEP 4: Verify that both datasets use identical test years

if original_test["year"].tolist() != transformed_test["year"].tolist():
    raise ValueError("The test periods do not match.")

if original_train["year"].max() != transformed_train["year"].max():
    raise ValueError("The training periods do not match.")


# STEP 5: Train the original regression

original_model = LinearRegression()

original_model.fit(
    original_train[original_features],
    original_train[target],
)

original_predictions = original_model.predict(
    original_test[original_features]
)


# STEP 6: Train the transformed regression

transformed_model = LinearRegression()

transformed_model.fit(
    transformed_train[transformed_features],
    transformed_train[target],
)

transformed_predictions = transformed_model.predict(
    transformed_test[transformed_features]
)


# STEP 7: Calculate the historical mean benchmark

historical_mean = original_train[target].mean()

benchmark_predictions = [
    historical_mean
] * len(original_test)


# STEP 8: Define a function to evaluate each model

def evaluate_model(actual_values, predicted_values):

    mae = mean_absolute_error(
        actual_values,
        predicted_values,
    )

    rmse = mean_squared_error(
        actual_values,
        predicted_values,
    ) ** 0.5

    return {
        "MAE": mae,
        "RMSE": rmse,
    }


# STEP 9: Evaluate all three models

actual_values = original_test[target]

original_results = evaluate_model(
    actual_values,
    original_predictions,
)

transformed_results = evaluate_model(
    actual_values,
    transformed_predictions,
)

benchmark_results = evaluate_model(
    actual_values,
    benchmark_predictions,
)


# STEP 10: Create the model comparison table

comparison = pd.DataFrame([
    {
        "model": "Historical Mean",
        **benchmark_results,
    },
    {
        "model": "Original Regression",
        **original_results,
    },
    {
        "model": "Transformed Regression",
        **transformed_results,
    },
])


# STEP 11: Display the comparison

print("\nGDP DRIVER MODEL COMPARISON")

print(comparison.round(4).to_string(index=False))

print("\nTRAINING PERIOD:")
print(
    original_train["year"].min(),
    "-",
    original_train["year"].max()
)

print("\nTESTING PERIOD:")
print(
    original_test["year"].min(),
    "-",
    original_test["year"].max()
)

print("\nTRAINING OBSERVATIONS:", len(original_train))
print("TESTING OBSERVATIONS:", len(original_test))


# STEP 12: Save individual model predictions

prediction_results = pd.DataFrame({
    "year": original_test["year"].values,
    "actual_gdp_growth": actual_values.values,
    "historical_mean_prediction": benchmark_predictions,
    "original_regression_prediction": original_predictions,
    "transformed_regression_prediction": transformed_predictions,
})

output_directory = Path("ml/outputs")
output_directory.mkdir(parents=True, exist_ok=True)

prediction_results.to_csv(
    output_directory / "gdp_driver_model_comparison_predictions.csv",
    index=False,
)


# STEP 13: Save evaluation results

comparison.to_csv(
    output_directory / "gdp_driver_model_comparison.csv",
    index=False,
)

print("\nMODEL COMPARISON OUTPUTS SAVED.")
