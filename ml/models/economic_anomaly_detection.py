

from pathlib import Path

import pandas as pd
import numpy as np


# STEP 1: DEFINE PROJECT AND FILE PATHS

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "anomaly_detection_prepared_data.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_anomaly_detection_results.csv"
)

FLAGGED_OUTPUT_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_anomalies_flagged.csv"
)


# STEP 2: DEFINE THE ANOMALY DETECTION FUNCTION

def detect_anomalies(indicator_data):

    indicator_data = indicator_data.copy()

    # Calculate the median
    median_value = indicator_data["value"].median()

    # Calculate absolute deviations from the median
    indicator_data["absolute_deviation"] = (
        indicator_data["value"] - median_value
    ).abs()

    # Calculate Median Absolute Deviation
    mad = indicator_data["absolute_deviation"].median()

    # Calculate robust Z-score
    if mad == 0:
        indicator_data["robust_z_score"] = np.nan
    else:
        indicator_data["robust_z_score"] = (
            0.6745
            * (indicator_data["value"] - median_value)
            / mad
        )

    # Calculate quartiles
    first_quartile = indicator_data["value"].quantile(0.25)
    third_quartile = indicator_data["value"].quantile(0.75)

    # Calculate interquartile range
    iqr = third_quartile - first_quartile

    # Calculate IQR boundaries
    lower_bound = first_quartile - (1.5 * iqr)
    upper_bound = third_quartile + (1.5 * iqr)

    # Apply robust Z-score threshold
    indicator_data["robust_z_anomaly"] = (
        indicator_data["robust_z_score"].abs() > 3.5
    )

    # Apply IQR threshold
    indicator_data["iqr_anomaly"] = (
        (indicator_data["value"] < lower_bound)
        | (indicator_data["value"] > upper_bound)
    )

    # Flag observations identified by either method
    indicator_data["is_anomaly"] = (
        indicator_data["robust_z_anomaly"]
        | indicator_data["iqr_anomaly"]
    )

    return indicator_data


# STEP 3: DEFINE THE COMPLETE MODEL EXECUTION FUNCTION

def run_economic_anomaly_detection():

    # LOAD THE PREPARED DATASET

    data = pd.read_csv(INPUT_PATH)

    data["period_end"] = pd.to_datetime(data["period_end"])

    print("\nLOADED PREPARED ANOMALY DETECTION DATA")
    print("Total observations:", len(data))


    # STEP 4: APPLY ANOMALY DETECTION TO EACH INDICATOR

    results = []

    indicators = data["indicator_name"].unique()

    for indicator in indicators:

        indicator_data = data[
            data["indicator_name"] == indicator
        ].copy()

        indicator_data = indicator_data.sort_values("period_end")

        detected_data = detect_anomalies(indicator_data)

        results.append(detected_data)


    # STEP 5: COMBINE RESULTS

    anomaly_results = pd.concat(
        results,
        ignore_index=True
    )

    anomaly_results = anomaly_results.sort_values(
        ["indicator_name", "period_end"]
    )


    # STEP 6: GENERATE SUMMARY

    print("\nANOMALY DETECTION SUMMARY")

    summary = anomaly_results.groupby("indicator_name").agg(
        total_observations=("value", "count"),
        robust_z_flags=("robust_z_anomaly", "sum"),
        iqr_flags=("iqr_anomaly", "sum"),
        total_anomalies=("is_anomaly", "sum")
    )

    print(summary)


    # STEP 7: DISPLAY FLAGGED OBSERVATIONS

    print("\nFLAGGED ECONOMIC OBSERVATIONS")

    flagged_observations = anomaly_results[
        anomaly_results["is_anomaly"] == True
    ]

    display_columns = [
        "indicator_name",
        "period_end",
        "value",
        "observation_status",
        "robust_z_score",
        "robust_z_anomaly",
        "iqr_anomaly"
    ]

    if flagged_observations.empty:

        print("No observations were flagged.")

    else:

        print(
            flagged_observations[display_columns].to_string(
                index=False
            )
        )


    # STEP 8: SAVE COMPLETE RESULTS

    anomaly_results.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print("\nCOMPLETE RESULTS SAVED")
    print(OUTPUT_PATH)


    # STEP 9: SAVE FLAGGED OBSERVATIONS

    flagged_observations.to_csv(
        FLAGGED_OUTPUT_PATH,
        index=False
    )

    print("\nFLAGGED OBSERVATIONS SAVED")
    print(FLAGGED_OUTPUT_PATH)

    return anomaly_results


# STEP 10: RUN ONLY WHEN EXECUTED DIRECTLY

if __name__ == "__main__":
    run_economic_anomaly_detection()
