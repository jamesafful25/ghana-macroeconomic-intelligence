
from pathlib import Path

import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# STEP 1: Load the transformed GDP driver dataset
data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_transformed_dataset.csv"
)


# STEP 2: Define the input variables (predictors)
features = [
    "inflation",
    "exchange_rate_pct_change",
    "current_account_balance_change",
    "government_debt_change",
    "government_net_lending_change",
]

# Define the variable we want to predict
target = "gdp_growth"


# STEP 3: Split the dataset chronologically
# Training data: 1991–2017
# Testing data: 2018–2024

train_data = data[data["year"] <= 2017].copy()
test_data = data[data["year"] >= 2018].copy()

X_train = train_data[features]
y_train = train_data[target]

X_test = test_data[features]
y_test = test_data[target]


# STEP 4: Create and train the regression model
model = LinearRegression()

model.fit(X_train, y_train)


# STEP 5: Generate GDP growth predictions
predictions = model.predict(X_test)


# STEP 6: Generate historical mean benchmark predictions
historical_mean = y_train.mean()

benchmark_predictions = [
    historical_mean
] * len(y_test)


# STEP 7: Evaluate the transformed regression
model_mae = mean_absolute_error(
    y_test,
    predictions
)

model_rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5


# STEP 8: Evaluate the historical mean benchmark
benchmark_mae = mean_absolute_error(
    y_test,
    benchmark_predictions
)

benchmark_rmse = mean_squared_error(
    y_test,
    benchmark_predictions
) ** 0.5


# STEP 9: Prepare prediction results
prediction_results = pd.DataFrame({
    "year": test_data["year"].values,
    "actual_gdp_growth": y_test.values,
    "predicted_gdp_growth": predictions,
    "historical_mean_prediction": benchmark_predictions,
})


# STEP 10: Display predictions
print("\nTRANSFORMED GDP GROWTH PREDICTIONS")

print(
    prediction_results.round(3).to_string(index=False)
)


# STEP 11: Display model evaluation
print("\nMODEL EVALUATION")

print("Training observations:", len(train_data))
print("Testing observations:", len(test_data))

print(
    "Training period:",
    train_data["year"].min(),
    "-",
    train_data["year"].max()
)

print(
    "Testing period:",
    test_data["year"].min(),
    "-",
    test_data["year"].max()
)

print("\nTRANSFORMED REGRESSION")
print("MAE:", round(model_mae, 4))
print("RMSE:", round(model_rmse, 4))

print("\nHISTORICAL MEAN BENCHMARK")
print("MAE:", round(benchmark_mae, 4))
print("RMSE:", round(benchmark_rmse, 4))


# STEP 12: Display regression coefficients
coefficients = pd.DataFrame({
    "variable": features,
    "coefficient": model.coef_,
})

print("\nTRANSFORMED REGRESSION COEFFICIENTS")

print(
    coefficients.round(4).to_string(index=False)
)

print("\nINTERCEPT:", round(model.intercept_, 4))


# STEP 13: Save model predictions and coefficients
output_directory = Path("ml/outputs")
output_directory.mkdir(parents=True, exist_ok=True)

prediction_results.to_csv(
    output_directory / "gdp_growth_transformed_predictions.csv",
    index=False
)

coefficients.to_csv(
    output_directory / "gdp_growth_transformed_coefficients.csv",
    index=False
)


# STEP 14: Save model evaluation results
evaluation_results = pd.DataFrame({
    "model": [
        "Transformed Regression",
        "Historical Mean",
    ],
    "MAE": [
        model_mae,
        benchmark_mae,
    ],
    "RMSE": [
        model_rmse,
        benchmark_rmse,
    ],
})

evaluation_results.to_csv(
    output_directory / "gdp_growth_transformed_model_evaluation.csv",
    index=False
)

print("\nTRANSFORMED MODEL OUTPUTS SAVED.")
