
from pathlib import Path

import pandas as pd


# 1. Load the original GDP driver modelling dataset
data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_model_dataset.csv"
)


# 2. Create a copy for transformations
transformed_data = data.copy()


# 3. Calculate annual exchange rate percentage change
transformed_data["exchange_rate_pct_change"] = (
    data["official_exchange_rate"].pct_change() * 100
)


# 4. Calculate annual changes in fiscal and external variables
transformed_data["current_account_balance_change"] = (
    data["current_account_balance_pct_gdp"].diff()
)

transformed_data["government_debt_change"] = (
    data["government_debt_pct_gdp"].diff()
)

transformed_data["government_net_lending_change"] = (
    data["government_net_lending_pct_gdp"].diff()
)


# 5. Select variables for the transformed model
model_variables = [
    "year",
    "gdp_growth",
    "inflation",
    "exchange_rate_pct_change",
    "current_account_balance_change",
    "government_debt_change",
    "government_net_lending_change",
]


# 6. Preserve source and observation-status information
metadata_columns = [
    column
    for column in data.columns
    if column.endswith(("_source", "_status"))
]

model_data = transformed_data[
    model_variables + metadata_columns
].copy()


# 7. Remove rows with missing transformed values
model_data = model_data.dropna(
    subset=model_variables
).reset_index(drop=True)


# 8. Save the transformed dataset
output_file = Path(
    "ml/outputs/ghana_gdp_driver_transformed_dataset.csv"
)

model_data.to_csv(output_file, index=False)


# 9. Display results
print("\nTRANSFORMED GDP DRIVER DATASET")

print(
    model_data[model_variables]
    .round(3)
    .to_string(index=False)
)

print("\nDATASET SHAPE:", model_data.shape)

print(
    "\nYEAR RANGE:",
    model_data["year"].min(),
    "-",
    model_data["year"].max()
)

print("\nMISSING VALUES:")
print(model_data[model_variables].isnull().sum())

print("\nTRANSFORMED DATASET SAVED TO:", output_file)
