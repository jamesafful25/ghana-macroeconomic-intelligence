import pandas as pd

from ml.preprocessing.prepare_economic_data import (
    prepare_economic_data
)


# STEP 1: Load prepared economic data
data = prepare_economic_data()


# STEP 2: Select Ghana inflation observations
inflation = data[
    data["indicator_code"] == "FP.CPI.TOTL.ZG"
].copy()


# STEP 3: Display source and observation status
print("\nGHANA INFLATION DATA OVERVIEW")

print(
    inflation.groupby(
        ["source_name", "observation_status"]
    ).agg(
        observations=("value", "count"),
        first_period=("period_start", "min"),
        last_period=("period_start", "max")
    )
)


# STEP 4: Display annual inflation observations
print("\nLATEST 15 INFLATION OBSERVATIONS")

print(
    inflation[
        [
            "period_start",
            "value",
            "source_name",
            "observation_status"
        ]
    ]
    .sort_values("period_start")
    .tail(15)
    .to_string(index=False)
)


# STEP 5: Display missing values
print("\nMISSING VALUES")

print(inflation.isnull().sum())