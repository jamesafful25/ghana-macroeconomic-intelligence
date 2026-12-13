
from pathlib import Path

import pandas as pd
import numpy as np


# 1. Load the modelling dataset

input_file = Path(
    "ml/outputs/ghana_gdp_driver_model_dataset.csv"
)

data = pd.read_csv(input_file)


# 2. Select the explanatory variables

predictors = [
    "inflation",
    "official_exchange_rate",
    "exports_pct_gdp",
    "imports_pct_gdp",
    "current_account_balance_pct_gdp",
    "government_debt_pct_gdp",
    "government_net_lending_pct_gdp",
]

X = data[predictors].copy()


# 3. Display descriptive statistics

print("\nDESCRIPTIVE STATISTICS")
print(data[predictors + ["gdp_growth"]].describe().round(3))


# 4. Calculate predictor correlations

print("\nPREDICTOR CORRELATIONS")
print(X.corr().round(3))


# 5. Standardize predictors

X_standardized = (
    X - X.mean()
) / X.std(ddof=0)


# 6. Calculate Variance Inflation Factors

vif_results = []

for column in X_standardized.columns:

    # Select the current variable

    target = X_standardized[column].to_numpy()

    # Select all remaining variables

    other_columns = X_standardized.drop(
        columns=[column]
    )

    other_variables = other_columns.to_numpy()

    # Add an intercept

    other_variables = np.column_stack([
        np.ones(len(other_variables)),
        other_variables
    ])

    # Estimate the current variable using other variables

    coefficients = np.linalg.lstsq(
        other_variables,
        target,
        rcond=None
    )[0]

    predicted = other_variables @ coefficients

    # Calculate R-squared

    residual_sum = np.sum(
        (target - predicted) ** 2
    )

    total_sum = np.sum(
        (target - target.mean()) ** 2
    )

    r_squared = 1 - (
        residual_sum / total_sum
    )

    # Calculate VIF

    if r_squared >= 1:
        vif = np.inf
    else:
        vif = 1 / (1 - r_squared)

    vif_results.append({
        "variable": column,
        "VIF": vif
    })


# 7. Display VIF results

vif_data = pd.DataFrame(vif_results)

vif_data = vif_data.sort_values(
    by="VIF",
    ascending=False
)

print("\nVARIANCE INFLATION FACTORS")
print(vif_data.round(3).to_string(index=False))


# 8. Examine exchange rate changes

data["exchange_rate_change_pct"] = (
    data["official_exchange_rate"].pct_change() * 100
)

print("\nEXCHANGE RATE ANNUAL PERCENTAGE CHANGES")

print(
    data[
        ["year", "official_exchange_rate", "exchange_rate_change_pct"]
    ].tail(15).round(3).to_string(index=False)
)


# 9. Save VIF results

output_file = Path(
    "ml/outputs/gdp_driver_vif.csv"
)

vif_data.to_csv(
    output_file,
    index=False
)

print("\nVIF RESULTS SAVED TO:", output_file)
