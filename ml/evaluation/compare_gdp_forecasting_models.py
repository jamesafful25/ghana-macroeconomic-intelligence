


import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from ml.preprocessing.select_model_data import select_model_data
from ml.preprocessing.prepare_economic_data import prepare_economic_data


# STEP 1: Load Ghana GDP growth data.

economic_data = prepare_economic_data()

gdp_data = select_model_data(
    economic_data=economic_data,
    indicator_code="NY.GDP.MKTP.KD.ZG",
    source_name="World Bank",
    include_unclassified=True
)

gdp_data = gdp_data.sort_values(
    "period_start"
).reset_index(drop=True)


# STEP 2: Define the common test period.

test_size = 13
training_size = len(gdp_data) - test_size

actual_values = []
historical_mean_predictions = []
naive_predictions = []
linear_predictions = []
random_forest_predictions = []


# STEP 3: Perform expanding-window forecasting.

for position in range(training_size, len(gdp_data)):

    historical_data = gdp_data.iloc[:position]

    actual_value = gdp_data.iloc[position]["value"]

    # MODEL A: Historical Mean.

    historical_mean = historical_data["value"].mean()

    # MODEL B: Naive Forecast.

    previous_year_value = historical_data.iloc[-1]["value"]

    # STEP 4: Prepare historical lag features.

    linear_training_data = historical_data.copy()

    linear_training_data["lag_1"] = (
        linear_training_data["value"].shift(1)
    )

    linear_training_data["lag_2"] = (
        linear_training_data["value"].shift(2)
    )

    linear_training_data["lag_3"] = (
        linear_training_data["value"].shift(3)
    )

    linear_training_data = linear_training_data.dropna()

    feature_columns = ["lag_1", "lag_2", "lag_3"]

    X_train = linear_training_data[feature_columns]
    y_train = linear_training_data["value"]

    # Prepare the next year's input features.

    X_test = pd.DataFrame({
        "lag_1": [historical_data.iloc[-1]["value"]],
        "lag_2": [historical_data.iloc[-2]["value"]],
        "lag_3": [historical_data.iloc[-3]["value"]]
    })

    # MODEL C: Linear Regression.

    linear_model = LinearRegression()

    linear_model.fit(X_train, y_train)

    linear_prediction = linear_model.predict(X_test)[0]

    # MODEL D: Random Forest.

    random_forest_model = RandomForestRegressor(
        n_estimators=200,
        max_depth=3,
        min_samples_leaf=3,
        random_state=42
    )

    random_forest_model.fit(X_train, y_train)

    random_forest_prediction = random_forest_model.predict(
        X_test
    )[0]

    # Store all predictions.

    actual_values.append(actual_value)

    historical_mean_predictions.append(historical_mean)

    naive_predictions.append(previous_year_value)

    linear_predictions.append(linear_prediction)

    random_forest_predictions.append(random_forest_prediction)


# STEP 5: Create the evaluation function.

def evaluate_forecast(actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    return {
        "MAE": mae,
        "RMSE": rmse
    }


# STEP 6: Evaluate all four models.

historical_mean_results = evaluate_forecast(
    actual_values,
    historical_mean_predictions
)

naive_results = evaluate_forecast(
    actual_values,
    naive_predictions
)

linear_results = evaluate_forecast(
    actual_values,
    linear_predictions
)

random_forest_results = evaluate_forecast(
    actual_values,
    random_forest_predictions
)


# STEP 7: Build the comparison table.

comparison = pd.DataFrame([
    {
        "model": "Historical Mean",
        **historical_mean_results
    },
    {
        "model": "Naive Forecast",
        **naive_results
    },
    {
        "model": "Linear Regression",
        **linear_results
    },
    {
        "model": "Random Forest",
        **random_forest_results
    }
])

comparison = comparison.sort_values(
    "MAE"
).reset_index(drop=True)


# STEP 8: Display forecast predictions.

forecast_results = pd.DataFrame({
    "year": gdp_data.iloc[training_size:]["period_start"].dt.year,
    "actual_growth": actual_values,
    "historical_mean": historical_mean_predictions,
    "naive_forecast": naive_predictions,
    "linear_regression": linear_predictions,
    "random_forest": random_forest_predictions
})


print("\nGHANA GDP GROWTH FORECAST COMPARISON")

print(forecast_results.to_string(index=False))

print("\nMODEL PERFORMANCE COMPARISON")

print(comparison.to_string(index=False))

print("\nBEST MODEL BASED ON MAE")

print(comparison.iloc[0]["model"])


# STEP 9: Save the model evaluation results.

output_path = "ml/outputs/gdp_forecasting_model_comparison.csv"

comparison.to_csv(
    output_path,
    index=False
)

print("\nMODEL COMPARISON SAVED TO:")

print(output_path)
