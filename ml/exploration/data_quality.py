
from ml.data.load_economic_data import load_economic_observations


# 1. Retrieve the economic observations
economic_data = load_economic_observations()


# 2. Check missing values
print("\nMISSING VALUES")
print(economic_data.isnull().sum())


# 3. Check duplicate records
print("\nDUPLICATE RECORDS")
print(economic_data.duplicated().sum())


# 4. Check data types
print("\nDATA TYPES")
print(economic_data.dtypes)


# 5. Examine the number of observations per indicator
print("\nOBSERVATIONS PER INDICATOR")
print(
    economic_data.groupby(
        ["indicator_name", "source_name"]
    ).size().to_string()
)


# 6. Examine observation status
print("\nOBSERVATION STATUS")
print(economic_data["observation_status"].value_counts())


# 7. Examine numerical values
print("\nNUMERICAL SUMMARY")
print(economic_data["value"].describe())
