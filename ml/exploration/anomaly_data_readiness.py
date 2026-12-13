

from pathlib import Path

import pandas as pd

from ml.data.load_economic_data import load_economic_observations


# STEP 1: DEFINE THE PROJECT FILE PATHS

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "anomaly_detection_input.csv"
)


# STEP 2: DEFINE THE DATA PREPARATION FUNCTION

def prepare_anomaly_detection_input():

    # 2.1 Load economic observations.

    data = load_economic_observations()

    print("\nLOADED ECONOMIC OBSERVATIONS")
    print("Total observations:", len(data))


    # 2.2 Select the three Ghana indicators.

    selected_indicators = [
        "GDP Growth",
        "Inflation",
        "Official Exchange Rate"
    ]

    selected_data = data[
        (data["indicator_name"].isin(selected_indicators))
        & (data["source_name"] == "World Bank")
    ].copy()

    print("\nSELECTED INDICATORS")
    print(selected_data["indicator_name"].value_counts())


    # 2.3 Convert values to numeric data.

    selected_data["value"] = pd.to_numeric(
        selected_data["value"],
        errors="coerce"
    )

    selected_data["period_end"] = pd.to_datetime(
        selected_data["period_end"],
        errors="coerce"
    )


    # 2.4 Remove future-dated observations.

    current_date = pd.Timestamp.today().normalize()

    future_observations = selected_data[
        selected_data["period_end"] > current_date
    ]

    selected_data = selected_data[
        selected_data["period_end"] <= current_date
    ].copy()

    print("\nFUTURE-DATED OBSERVATIONS EXCLUDED")
    print(len(future_observations))


    # 2.5 Check data quality for each indicator.

    print("\nANOMALY DATA READINESS REPORT")

    for indicator in selected_indicators:

        indicator_data = selected_data[
            selected_data["indicator_name"] == indicator
        ].copy()

        indicator_data = indicator_data.sort_values(
            "period_end"
        )

        print("\n-----------------------------------")
        print("INDICATOR:", indicator)
        print("-----------------------------------")

        print("Number of observations:", len(indicator_data))

        print(
            "Date coverage:",
            indicator_data["period_end"].min(),
            "to",
            indicator_data["period_end"].max()
        )

        print(
            "Missing numeric values:",
            indicator_data["value"].isna().sum()
        )

        print(
            "Duplicate dates:",
            indicator_data["period_end"].duplicated().sum()
        )

        print("\nObservation status:")
        print(indicator_data["observation_status"].value_counts())

        print("\nNumerical summary:")
        print(indicator_data["value"].describe())


    # 2.6 Display the final selected data.

    print("\nFINAL SELECTED DATA SAMPLE")

    print(
        selected_data[
            [
                "indicator_name",
                "source_name",
                "period_end",
                "value",
                "observation_status"
            ]
        ].head(10).to_string(index=False)
    )


    # 2.7 Save the validated dataset.

    selected_data.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print("\nVALIDATED DATASET SAVED")
    print(OUTPUT_PATH)


    # 2.8 Return the prepared DataFrame.

    return selected_data


# STEP 3: SUPPORT DIRECT SCRIPT EXECUTION

if __name__ == "__main__":

    prepare_anomaly_detection_input()
