
import numpy as np
import pandas as pd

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


# STEP 2: Create historical GDP growth features.

gdp_data["lag_1"] = gdp_data["value"].shift(1)
gdp_data["lag_2"] = gdp_data["value"].shift(2)
gdp_data["lag_3"] = gdp_data["value"].shift(3)


# STEP 3: Define model features and target.

feature_columns = [
    "lag_1",
    "lag_2",
    "lag_3"
]

model_data = gdp_data.dropna().reset_index(drop=True)

X = model_data[feature_columns]
y = model_data["value"]


# STEP 4: Define the test period.

test_size = 13
training_size = len(model_data) - test_size

actual_values = []
random_forest_predictions = []


# STEP 5: Perform expanding-window forecasting.

for position in range(training_size, len(model_data)):

    X_train = X.iloc[:position]
    y_train = y.iloc[:position]

    X_test = X.iloc[[position]]

    actual_value = y.iloc[position]

    # Create the Random Forest model.
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=3,
        min_samples_leaf=3,
        random_state=42
    )

    # Train the model using historical observations.
    model.fit(X_train, y_train)

    # Predict GDP growth for the next year.
    prediction = model.predict(X_test)[0]

    actual_values.append(actual_value)
    random_forest_predictions.append(prediction)


# STEP 6: Evaluate forecasting performance.

mae = mean_absolute_error(
    actual_values,
    random_forest_predictions
)

rmse = np.sqrt(
    mean_squared_error(
        actual_values,
        random_forest_predictions
    )
)


# STEP 7: Display individual predictions.

results = pd.DataFrame({
    "year": model_data.iloc[training_size:]["period_start"].dt.year,
    "actual_growth": actual_values,
    "random_forest_prediction": random_forest_predictions
})


print("\nGHANA GDP GROWTH RANDOM FOREST FORECAST")

print(results.to_string(index=False))


# STEP 8: Display evaluation metrics.

print("\nRANDOM FOREST PERFORMANCE")

print("MAE:", mae)
print("RMSE:", rmse)
