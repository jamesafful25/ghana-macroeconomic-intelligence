

from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# 1. Load the modelling dataset

input_file = Path(
    "ml/outputs/ghana_gdp_driver_model_dataset.csv"
)

data = pd.read_csv(input_file)


# 2. Define the target variable

target = "gdp_growth"


# 3. Select the initial explanatory variables

predictors = [
    "inflation",
    "official_exchange_rate",
    "current_account_balance_pct_gdp",
    "government_net_lending_pct_gdp",
]


# 4. Separate input variables and target

X = data[predictors]
y = data[target]


# 5. Create a chronological training and test split

split_position = int(len(data) * 0.8)

X_train = X.iloc[:split_position]
X_test = X.iloc[split_position:]

y_train = y.iloc[:split_position]
y_test = y.iloc[split_position:]

test_years = data["year"].iloc[split_position:]


# 6. Create and train the regression model

model = LinearRegression()

model.fit(
    X_train,
    y_train
)


# 7. Generate predictions

predictions = model.predict(X_test)


# 8. Evaluate model performance

mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = np.sqrt(
    mean_squared_error(
        y_test,
        predictions
    )
)


# 9. Display actual and predicted GDP growth

results = pd.DataFrame({
    "year": test_years.values,
    "actual_gdp_growth": y_test.values,
    "predicted_gdp_growth": predictions,
})

print("\nGDP GROWTH REGRESSION PREDICTIONS")
print(results.round(3).to_string(index=False))


# 10. Display model coefficients

coefficients = pd.DataFrame({
    "variable": predictors,
    "coefficient": model.coef_,
})

print("\nREGRESSION COEFFICIENTS")
print(coefficients.round(4).to_string(index=False))

print("\nINTERCEPT:", round(model.intercept_, 4))


# 11. Display evaluation metrics

print("\nMODEL EVALUATION")
print("Training observations:", len(X_train))
print("Testing observations:", len(X_test))
print("Test period:", test_years.min(), "-", test_years.max())
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))


# 12. Save predictions and coefficients

output_directory = Path("ml/outputs")
output_directory.mkdir(parents=True, exist_ok=True)

results.to_csv(
    output_directory / "gdp_driver_regression_predictions.csv",
    index=False,
)

coefficients.to_csv(
    output_directory / "gdp_driver_regression_coefficients.csv",
    index=False,
)

print("\nREGRESSION OUTPUTS SAVED.")
