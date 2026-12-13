
from pathlib import Path

import pandas as pd


# 1. Load the GDP driver modelling dataset
data = pd.read_csv(
    "ml/outputs/ghana_gdp_driver_model_dataset.csv"
)


# 2. Define the economic variables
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


# 3. Examine relationships with time
print("\nTIME TREND CORRELATIONS")

for variable in variables:
    correlation = data["year"].corr(data[variable])

    print(f"{variable}: {correlation:.3f}")


# 4. Calculate annual changes
difference_data = data[variables].diff().dropna()

print("\nFIRST DIFFERENCES SUMMARY")
print(difference_data.describe().round(3))


# 5. Examine exchange rate changes
exchange_data = pd.DataFrame({
    "year": data["year"],
    "exchange_rate": data["official_exchange_rate"],
})

exchange_data["annual_change"] = (
    exchange_data["exchange_rate"].diff()
)

exchange_data["percentage_change"] = (
    exchange_data["exchange_rate"].pct_change() * 100
)

print("\nEXCHANGE RATE LEVELS AND CHANGES")
print(exchange_data.tail(15).round(3).to_string(index=False))


# 6. Save first differences
output_file = Path(
    "ml/outputs/gdp_driver_first_differences.csv"
)

difference_data.insert(
    0,
    "year",
    data["year"].iloc[1:].values
)

difference_data.to_csv(output_file, index=False)

print("\nFIRST DIFFERENCES SAVED TO:", output_file)
