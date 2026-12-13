
from ml.preprocessing.prepare_economic_data import (
    prepare_economic_data
)


# 1. Load the prepared dataset
economic_data = prepare_economic_data()


# 2. Group observations by indicator and source
diagnostics = (
    economic_data
    .groupby(
        ["indicator_name", "indicator_code", "source_name"]
    )
    .agg(
        observations=("id", "count"),
        first_date=("period_start", "min"),
        latest_date=("period_start", "max"),
        actual_count=(
            "observation_status",
            lambda values: (values == "Actual").sum()
        ),
        estimate_count=(
            "observation_status",
            lambda values: (values == "Estimate").sum()
        ),
        unclassified_count=(
            "observation_status",
            lambda values: (values == "Unclassified").sum()
        )
    )
    .reset_index()
)


# 3. Calculate the median number of days between observations
def calculate_median_interval(group):
    dates = (
        group["period_start"]
        .drop_duplicates()
        .sort_values()
    )

    intervals = dates.diff().dt.days.dropna()

    if len(intervals) == 0:
        return None

    return intervals.median()


median_intervals = (
    economic_data
    .groupby(
        ["indicator_name", "indicator_code", "source_name"]
    )
    .apply(
        calculate_median_interval,
        include_groups=False
    )
    .reset_index(name="median_interval_days")
)


# 4. Combine the diagnostic results
diagnostics = diagnostics.merge(
    median_intervals,
    on=["indicator_name", "indicator_code", "source_name"]
)


# 5. Display results
print("\nSERIES DIAGNOSTICS")

print(
    diagnostics.to_string(index=False)
)

print("\nOBSERVATION STATUS SUMMARY")

print(
    economic_data.groupby(
        ["source_name", "observation_status"]
    ).size().to_string()
)
