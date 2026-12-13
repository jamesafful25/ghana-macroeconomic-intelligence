
import numpy as np
import pandas as pd

from sklearn.metrics import mean_absolute_error, mean_squared_error

from ml.preprocessing.select_model_data import select_model_data
from ml.preprocessing.prepare_economic_data import prepare_economic_data


# STEP 1: Load and select Ghana GDP growth data.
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


# STEP 2: Reserve the final 13 years for testing.
test_size = 13
training_size = len(gdp_data) - test_size


# STEP 3: Store actual values and predictions.
actual_values = []
mean_predictions = []
naive_predictions = []


# STEP 4: Perform expanding-window forecasting.
for position in range(training_size, len(gdp_data)):

    historical_data = gdp_data.iloc[:position]

    actual_value = gdp_data.iloc[position]["value"]

    historical_mean = historical_data["value"].mean()

    previous_year_value = historical_data.iloc[-1]["value"]

    actual_values.append(actual_value)
    mean_predictions.append(historical_mean)
    naive_predictions.append(previous_year_value)


# STEP 5: Calculate evaluation metrics.
def evaluate_forecast(actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    return {
        "MAE": mae,
        "RMSE": rmse
    }


mean_results = evaluate_forecast(
    actual_values,
    mean_predictions
)

naive_results = evaluate_forecast(
    actual_values,
    naive_predictions
)


# STEP 6: Display individual predictions.
results = pd.DataFrame({
    "year": gdp_data.iloc[training_size:]["period_start"].dt.year,
    "actual_growth": actual_values,
    "historical_mean_prediction": mean_predictions,
    "naive_prediction": naive_predictions
})


print("\nGDP GROWTH FORECASTING BENCHMARKS")
print(results.to_string(index=False))

print("\nHISTORICAL MEAN RESULTS")
print(mean_results)

print("\nNAIVE FORECAST RESULTS")
print(naive_results)
