
from pathlib import Path

import pandas as pd


# STEP 1: DEFINE PROJECT FILE PATHS

PROJECT_ROOT = Path(__file__).resolve().parents[2]

ANOMALY_INPUT_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "anomaly_detection_prepared_data.csv"
)

ANOMALY_RESULTS_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_anomaly_detection_results.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_risk_input.csv"
)


# STEP 2: DEFINE THE RISK DATA PREPARATION FUNCTION

def prepare_economic_risk_data():

    # LOAD THE PREPARED ECONOMIC OBSERVATIONS

    economic_data = pd.read_csv(ANOMALY_INPUT_FILE)

    print("\nLOADED ECONOMIC OBSERVATIONS")
    print("Number of observations:", len(economic_data))
    print(economic_data.head())


    # STEP 3: LOAD THE ANOMALY DETECTION RESULTS

    anomaly_data = pd.read_csv(ANOMALY_RESULTS_FILE)

    print("\nLOADED ANOMALY DETECTION RESULTS")
    print("Number of observations:", len(anomaly_data))
    print(anomaly_data.head())


    # STEP 4: IDENTIFY THE COLUMNS NEEDED FOR RISK MONITORING

    print("\nECONOMIC DATA COLUMNS")
    print(economic_data.columns.tolist())

    print("\nANOMALY DATA COLUMNS")
    print(anomaly_data.columns.tolist())


    # STEP 5: CHECK REQUIRED COLUMNS

    required_economic_columns = [
        "indicator_name",
        "period_end",
        "value",
        "observation_status",
    ]

    required_anomaly_columns = [
        "indicator_name",
        "period_end",
        "is_anomaly",
    ]

    for column in required_economic_columns:
        if column not in economic_data.columns:
            raise ValueError(
                f"Missing column in economic data: {column}"
            )

    for column in required_anomaly_columns:
        if column not in anomaly_data.columns:
            raise ValueError(
                f"Missing column in anomaly data: {column}"
            )


    # STEP 6: CONVERT DATES AND VALUES

    economic_data["period_end"] = pd.to_datetime(
        economic_data["period_end"]
    )

    economic_data["value"] = pd.to_numeric(
        economic_data["value"],
        errors="coerce"
    )

    anomaly_data["period_end"] = pd.to_datetime(
        anomaly_data["period_end"]
    )


    # STEP 7: SELECT THE REQUIRED ANOMALY INFORMATION

    anomaly_columns = [
        "indicator_name",
        "period_end",
        "is_anomaly",
    ]

    anomaly_data = anomaly_data[anomaly_columns].copy()


    # STEP 8: COMBINE ECONOMIC OBSERVATIONS AND ANOMALY RESULTS

    risk_data = economic_data.merge(
        anomaly_data,
        on=["indicator_name", "period_end"],
        how="left"
    )

    risk_data["is_anomaly"] = (
        risk_data["is_anomaly"]
        .fillna(False)
        .astype(bool)
    )


    # STEP 9: SORT THE COMBINED OBSERVATIONS

    risk_data = risk_data.sort_values(
        by=["indicator_name", "period_end"]
    ).reset_index(drop=True)


    # STEP 10: DISPLAY THE PREPARED RISK DATASET

    print("\nECONOMIC RISK INPUT DATASET")
    print("Total observations:", len(risk_data))

    print("\nOBSERVATIONS BY INDICATOR")
    print(
        risk_data.groupby("indicator_name").size()
    )

    print("\nANOMALY FLAGS BY INDICATOR")
    print(
        risk_data.groupby("indicator_name")["is_anomaly"].sum()
    )

    print("\nOBSERVATION STATUS")
    print(
        risk_data.groupby(
            ["indicator_name", "observation_status"]
        ).size()
    )

    print("\nPREVIEW")
    print(risk_data.head(10))


    # STEP 11: SAVE THE PREPARED DATASET

    risk_data.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nRISK INPUT DATASET SAVED")
    print(OUTPUT_FILE)

    return risk_data


# STEP 12: RUN ONLY WHEN EXECUTED DIRECTLY

if __name__ == "__main__":
    prepare_economic_risk_data()
