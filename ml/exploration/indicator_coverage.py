
from ml.data.load_economic_data import load_economic_observations


# 1. Load the economic observations
economic_data = load_economic_observations()


# 2. Convert dates into datetime
economic_data["period_start"] = (
    economic_data["period_start"].astype("datetime64[ns]")
)


# 3. Group observations by indicator and source
coverage = (
    economic_data
    .groupby(
        ["indicator_name", "indicator_code", "source_name"]
    )
    .agg(
        total_observations=("id", "count"),
        first_observation=("period_start", "min"),
        latest_observation=("period_start", "max")
    )
    .reset_index()
)


# 4. Calculate the approximate historical coverage in years
coverage["coverage_years"] = (
    coverage["latest_observation"]
    - coverage["first_observation"]
).dt.days / 365.25


# 5. Sort by source and indicator
coverage = coverage.sort_values(
    by=["source_name", "indicator_name"]
)


# 6. Display the results
print("\nECONOMIC INDICATOR COVERAGE")

print(
    coverage.to_string(index=False)
)

print("\nTOTAL INDICATORS")
print(len(coverage))
