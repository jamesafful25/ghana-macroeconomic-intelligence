

from pathlib import Path

import pandas as pd


# STEP 1: DEFINE PROJECT FILE PATHS

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_risk_input.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_risk_indicators.csv"
)


# STEP 2: DEFINE PROVISIONAL RISK THRESHOLDS

GDP_LOW_GROWTH_THRESHOLD = 3.0

INFLATION_MODERATE_THRESHOLD = 10.0
INFLATION_HIGH_THRESHOLD = 20.0

FX_MODERATE_DEPRECIATION_THRESHOLD = 10.0
FX_HIGH_DEPRECIATION_THRESHOLD = 20.0


# STEP 3: DEFINE GDP CLASSIFICATION FUNCTION

def classify_gdp_growth(value):

    if pd.isna(value):
        return "Insufficient Data"

    if value < 0:
        return "High Risk"

    if value < GDP_LOW_GROWTH_THRESHOLD:
        return "Moderate Risk"

    return "Low Risk"


# STEP 4: DEFINE INFLATION CLASSIFICATION FUNCTION

def classify_inflation(value):

    if pd.isna(value):
        return "Insufficient Data"

    if value >= INFLATION_HIGH_THRESHOLD:
        return "High Risk"

    if value >= INFLATION_MODERATE_THRESHOLD:
        return "Moderate Risk"

    return "Low Risk"


# STEP 5: DEFINE EXCHANGE-RATE CLASSIFICATION FUNCTION

def classify_exchange_rate(value):

    if pd.isna(value):
        return "Insufficient Data"

    # Negative depreciation represents appreciation.
    if value < 0:
        return "Low Risk"

    if value >= FX_HIGH_DEPRECIATION_THRESHOLD:
        return "High Risk"

    if value >= FX_MODERATE_DEPRECIATION_THRESHOLD:
        return "Moderate Risk"

    return "Low Risk"


# STEP 6: DEFINE THE COMPLETE RISK ANALYSIS FUNCTION

def run_economic_risk_indicators():

    # LOAD THE PREPARED ECONOMIC RISK DATA

    risk_data = pd.read_csv(INPUT_FILE)

    risk_data["period_end"] = pd.to_datetime(
        risk_data["period_end"]
    )

    risk_data["value"] = pd.to_numeric(
        risk_data["value"],
        errors="coerce"
    )

    print("\nLOADED ECONOMIC RISK DATA")
    print("Total observations:", len(risk_data))


    # STEP 7: CREATE THE RISK CLASSIFICATION COLUMN

    risk_data["risk_level"] = "Not Classified"

    gdp_mask = (
        risk_data["indicator_name"] == "GDP Growth"
    )

    inflation_mask = (
        risk_data["indicator_name"] == "Inflation"
    )

    exchange_rate_mask = (
        risk_data["indicator_name"]
        == "Official Exchange Rate Annual Percentage Change"
    )

    risk_data.loc[gdp_mask, "risk_level"] = (
        risk_data.loc[gdp_mask, "value"]
        .apply(classify_gdp_growth)
    )

    risk_data.loc[inflation_mask, "risk_level"] = (
        risk_data.loc[inflation_mask, "value"]
        .apply(classify_inflation)
    )

    risk_data.loc[exchange_rate_mask, "risk_level"] = (
        risk_data.loc[exchange_rate_mask, "value"]
        .apply(classify_exchange_rate)
    )


    # STEP 8: CREATE A SEPARATE ANOMALY WARNING

    risk_data["anomaly_warning"] = (
        risk_data["is_anomaly"]
        .map({
            True: "Unusual Historical Movement",
            False: "No Statistical Anomaly Flag"
        })
    )


    # STEP 9: CREATE THE MONITORING SUMMARY

    print("\nECONOMIC RISK CLASSIFICATION")

    print(
        risk_data.groupby(
            ["indicator_name", "risk_level"]
        ).size()
    )

    print("\nANOMALY WARNING SUMMARY")

    print(
        risk_data.groupby(
            ["indicator_name", "anomaly_warning"]
        ).size()
    )


    # STEP 10: DISPLAY THE LATEST OBSERVATION FOR EACH INDICATOR

    latest_observations = (
        risk_data.sort_values("period_end")
        .groupby("indicator_name")
        .tail(1)
    )

    print("\nLATEST AVAILABLE OBSERVATIONS")

    print(
        latest_observations[
            [
                "indicator_name",
                "period_end",
                "value",
                "risk_level",
                "is_anomaly",
                "observation_status",
            ]
        ].to_string(index=False)
    )


    # STEP 11: SAVE THE ECONOMIC RISK RESULTS

    risk_data.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nECONOMIC RISK INDICATORS SAVED")
    print(OUTPUT_FILE)

    return risk_data


# STEP 12: RUN ONLY WHEN EXECUTED DIRECTLY

if __name__ == "__main__":
    run_economic_risk_indicators()
