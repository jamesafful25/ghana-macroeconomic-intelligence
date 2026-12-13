
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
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


# STEP 2: Create historical GDP growth features.

gdp_data["growth_lag_1"] = gdp_data["value"].shift(1)
gdp_data["growth_lag_2"] = gdp_data["value"].shift(2)
gdp_data["growth_lag_3"] = gdp_data["value"].shift(3)


# STEP 3: Remove rows without three years of history.

model_data = gdp_data.dropna().reset_index(drop=True)


# STEP 4: Define model inputs and target.

feature_columns = [
    "growth_lag_1",
    "growth_lag_2",
    "growth_lag_3"
]

X = model_data[feature_columns]
y = model_data["value"]


# STEP 5: Reserve the final 13 years for testing.

test_size = 13
training_size = len(model_data) - test_size

actual_values = []
linear_predictions = []


# STEP 6: Perform expanding-window forecasting.

for position in range(training_size, len(model_data)):

    X_train = X.iloc[:position]
    y_train = y.iloc[:position]

    X_test = X.iloc[[position]]

    actual_value = y.iloc[position]

    model = LinearRegression()

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)[0]

    actual_values.append(actual_value)
    linear_predictions.append(prediction)


# STEP 7: Evaluate the model.

mae = mean_absolute_error(
    actual_values,
    linear_predictions
)

rmse = np.sqrt(
    mean_squared_error(
        actual_values,
        linear_predictions
    )
)


# STEP 8: Display forecast results.

results = pd.DataFrame({
    "year": model_data.iloc[training_size:]["period_start"].dt.year,
    "actual_growth": actual_values,
    "linear_regression_prediction": linear_predictions
})


print("\nGHANA GDP GROWTH LINEAR REGRESSION FORECAST")
print(results.to_string(index=False))

print("\nLINEAR REGRESSION PERFORMANCE")
print("MAE:", mae)
print("RMSE:", rmse)
