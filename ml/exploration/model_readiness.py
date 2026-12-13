
from ml.preprocessing.select_model_data import select_model_data
from ml.preprocessing.prepare_economic_data import prepare_economic_data


# STEP 1: Load the prepared economic dataset.
economic_data = prepare_economic_data()


# STEP 2: Select Ghana GDP growth from the World Bank.
gdp_data = select_model_data(
    economic_data=economic_data,
    indicator_code="NY.GDP.MKTP.KD.ZG",
    source_name="World Bank",
    include_unclassified=True
)


# STEP 3: Check for duplicate annual periods.
duplicate_periods = gdp_data[
    gdp_data.duplicated(
        subset=["period_start"],
        keep=False
    )
]


# STEP 4: Identify missing years.
observed_years = set(
    gdp_data["period_start"].dt.year
)

first_year = gdp_data["period_start"].dt.year.min()
latest_year = gdp_data["period_start"].dt.year.max()

expected_years = set(
    range(first_year, latest_year + 1)
)

missing_years = sorted(
    expected_years - observed_years
)


# STEP 5: Calculate year-to-year changes.
gdp_data["previous_year_growth"] = (
    gdp_data["value"].shift(1)
)

gdp_data["growth_change"] = (
    gdp_data["value"]
    - gdp_data["previous_year_growth"]
)


# STEP 6: Identify unusually large movements.
q1 = gdp_data["value"].quantile(0.25)
q3 = gdp_data["value"].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

unusual_observations = gdp_data[
    (gdp_data["value"] < lower_bound)
    | (gdp_data["value"] > upper_bound)
]


# STEP 7: Display the diagnostic results.
print("\nGDP GROWTH MODEL READINESS")

print("\nTOTAL OBSERVATIONS:")
print(len(gdp_data))

print("\nDATE COVERAGE:")
print(first_year, "to", latest_year)

print("\nEXPECTED ANNUAL OBSERVATIONS:")
print(len(expected_years))

print("\nMISSING YEARS:")
print(missing_years)

print("\nDUPLICATE PERIODS:")
print(len(duplicate_periods))

print("\nUNUSUAL GDP GROWTH OBSERVATIONS:")
print(
    unusual_observations[
        ["period_start", "value"]
    ].to_string(index=False)
)

print("\nYEAR-TO-YEAR CHANGES:")
print(
    gdp_data[
        ["period_start", "value", "growth_change"]
    ].tail(10).to_string(index=False)
)
