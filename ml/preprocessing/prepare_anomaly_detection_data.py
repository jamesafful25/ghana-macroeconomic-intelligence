

from pathlib import Path

import pandas as pd


# STEP 1: DEFINE PROJECT AND FILE PATHS

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "anomaly_detection_input.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "anomaly_detection_prepared_data.csv"
)


# STEP 2: DEFINE THE PREPARATION FUNCTION

def prepare_anomaly_detection_data():

    # LOAD THE VALIDATED DATASET

    data = pd.read_csv(INPUT_PATH)

    data["period_end"] = pd.to_datetime(data["period_end"])

    print("\nLOADED ANOMALY DETECTION INPUT")
    print("Total observations:", len(data))


    # STEP 3: SEPARATE THE THREE INDICATORS

    gdp_data = data[
        data["indicator_name"] == "GDP Growth"
    ].copy()

    inflation_data = data[
        data["indicator_name"] == "Inflation"
    ].copy()

    exchange_rate_data = data[
        data["indicator_name"] == "Official Exchange Rate"
    ].copy()


    # STEP 4: SORT EXCHANGE-RATE OBSERVATIONS BY DATE

    exchange_rate_data = exchange_rate_data.sort_values(
        "period_end"
    ).copy()


    # STEP 5: CALCULATE ANNUAL EXCHANGE-RATE PERCENTAGE CHANGE

    exchange_rate_data["previous_year_exchange_rate"] = (
        exchange_rate_data["value"].shift(1)
    )

    exchange_rate_data["value"] = (
        (
            exchange_rate_data["value"]
            - exchange_rate_data["previous_year_exchange_rate"]
        )
        / exchange_rate_data["previous_year_exchange_rate"]
    ) * 100

    exchange_rate_data["indicator_name"] = (
        "Official Exchange Rate Annual Percentage Change"
    )

    # The first observation has no previous year for comparison.
    exchange_rate_data = exchange_rate_data.dropna(
        subset=["value"]
    ).copy()


    # STEP 6: COMBINE THE THREE INDICATORS

    prepared_data = pd.concat(
        [
            gdp_data,
            inflation_data,
            exchange_rate_data
        ],
        ignore_index=True
    )

    prepared_data = prepared_data.sort_values(
        ["indicator_name", "period_end"]
    ).reset_index(drop=True)


    # STEP 7: DISPLAY THE PREPARED DATA SUMMARY

    print("\nPREPARED ANOMALY DETECTION DATA")

    summary = prepared_data.groupby("indicator_name").agg(
        total_observations=("value", "count"),
        first_observation=("period_end", "min"),
        last_observation=("period_end", "max"),
        minimum_value=("value", "min"),
        maximum_value=("value", "max")
    )

    print(summary)


    # STEP 8: DISPLAY EXCHANGE-RATE PERCENTAGE CHANGES

    print("\nEXCHANGE-RATE ANNUAL PERCENTAGE CHANGES")

    print(
        exchange_rate_data[
            [
                "period_end",
                "previous_year_exchange_rate",
                "value",
                "observation_status"
            ]
        ].tail(15).to_string(index=False)
    )


    # STEP 9: SAVE THE PREPARED DATASET

    prepared_data.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print("\nPREPARED DATASET SAVED")
    print(OUTPUT_PATH)

    return prepared_data


# STEP 10: RUN ONLY WHEN EXECUTED DIRECTLY

if __name__ == "__main__":
    prepare_anomaly_detection_data()
