
import pandas as pd

from ml.data.load_economic_data import load_economic_observations


def prepare_economic_data():

    # 1. Retrieve observations from MySQL
    economic_data = load_economic_observations()

    # 2. Convert observation dates into datetime
    economic_data["period_start"] = pd.to_datetime(
        economic_data["period_start"],
        errors="raise"
    )

    economic_data["period_end"] = pd.to_datetime(
        economic_data["period_end"],
        errors="raise"
    )

    # 3. Convert economic values into numeric values
    economic_data["value"] = pd.to_numeric(
        economic_data["value"],
        errors="raise"
    )

    # 4. Check that observation dates are valid
    invalid_dates = (
        economic_data["period_start"]
        > economic_data["period_end"]
    )

    if invalid_dates.any():
        raise ValueError("Some observations have invalid date ranges.")

    # 5. Sort observations by indicator and date
    economic_data = economic_data.sort_values(
        by=["indicator_code", "period_start"]
    )

    # 6. Reset the DataFrame index
    economic_data = economic_data.reset_index(drop=True)

    return economic_data


if __name__ == "__main__":

    prepared_data = prepare_economic_data()

    print("\nPREPARED DATA")
    print(prepared_data.head(10))

    print("\nUPDATED DATA TYPES")
    print(prepared_data.dtypes)

    print("\nNUMERICAL SUMMARY")
    print(prepared_data["value"].describe())

    print("\nTOTAL OBSERVATIONS")
    print(len(prepared_data))

    print("\nOBSERVATION STATUS BY SOURCE")

    print(
        prepared_data.groupby(
            ["source_name", "observation_status"]
        ).size().to_string()
    )
