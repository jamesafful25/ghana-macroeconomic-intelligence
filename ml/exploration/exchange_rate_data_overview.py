import pandas as pd

from ml.preprocessing.prepare_economic_data import (
    prepare_economic_data
)


# STEP 1: Load economic data
data = prepare_economic_data()


# STEP 2: Select World Bank exchange-rate observations
exchange_rate = data[
    (data["indicator_code"] == "PA.NUS.FCRF")
    & (data["source_name"] == "World Bank")
].copy()


# STEP 3: Sort observations chronologically
exchange_rate = exchange_rate.sort_values(
    "period_start"
).reset_index(drop=True)


# STEP 4: Display dataset overview
print("\nGHANA EXCHANGE RATE DATA OVERVIEW")

print("Number of observations:", len(exchange_rate))

print(
    "Year coverage:",
    exchange_rate["period_start"].min(),
    "-",
    exchange_rate["period_start"].max()
)

print("\nOBSERVATION STATUS")

print(exchange_rate["observation_status"].value_counts())


# STEP 5: Display latest observations
print("\nLATEST 15 EXCHANGE RATE OBSERVATIONS")

print(
    exchange_rate[
        [
            "period_start",
            "value",
            "observation_status"
        ]
    ].tail(15).to_string(index=False)
)


# STEP 6: Calculate annual depreciation
exchange_rate["depreciation_pct"] = (
    exchange_rate["value"].pct_change() * 100
)


# STEP 7: Display latest depreciation figures
print("\nLATEST 15 ANNUAL DEPRECIATION FIGURES")

print(
    exchange_rate[
        [
            "period_start",
            "value",
            "depreciation_pct"
        ]
    ].tail(15).round(3).to_string(index=False)
)


# STEP 8: Check missing values
print("\nMISSING VALUES")

print(exchange_rate.isnull().sum())