
from pathlib import Path

import pandas as pd


# 1. Load the modelling dataset

input_file = Path(
    "ml/outputs/ghana_gdp_driver_model_dataset.csv"
)

economic_data = pd.read_csv(input_file)


# 2. Select the eight numerical economic variables

variables = [
    "gdp_growth",
    "inflation",
    "official_exchange_rate",
    "exports_pct_gdp",
    "imports_pct_gdp",
    "current_account_balance_pct_gdp",
    "government_debt_pct_gdp",
    "government_net_lending_pct_gdp",
]

analysis_data = economic_data[variables]


# 3. Calculate Pearson correlation coefficients

correlation_matrix = analysis_data.corr(
    method="pearson"
)


# 4. Display correlations with GDP growth

gdp_correlations = (
    correlation_matrix["gdp_growth"]
    .drop("gdp_growth")
    .sort_values(ascending=False)
)


print("\nCORRELATION WITH GDP GROWTH")
print(gdp_correlations.round(3))


# 5. Display the complete correlation matrix

print("\nCOMPLETE CORRELATION MATRIX")
print(correlation_matrix.round(3))


# 6. Save the results

output_directory = Path("ml/outputs")
output_directory.mkdir(parents=True, exist_ok=True)

correlation_matrix.to_csv(
    output_directory / "gdp_driver_correlation_matrix.csv"
)

gdp_correlations.to_csv(
    output_directory / "gdp_growth_correlations.csv",
    header=["correlation"],
)

print("\nCORRELATION RESULTS SAVED.")
