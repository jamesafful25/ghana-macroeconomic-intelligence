import csv

from pathlib import Path

from fastapi import APIRouter, HTTPException


router = APIRouter(
    prefix="/anomaly-detection",
    tags=["Anomaly Detection"]
)


# STEP 1: Locate the project root

PROJECT_ROOT = Path(__file__).resolve().parents[5]


# STEP 2: Locate the flagged anomalies CSV

ANOMALY_CSV_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_anomalies_flagged.csv"
)


# STEP 3: Create the anomaly detection endpoint

@router.get("/")
def get_economic_anomalies():

    # Check whether the CSV file exists

    if not ANOMALY_CSV_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail="Economic anomaly records were not found."
        )

    # STEP 4: Read the CSV file

    try:

        with open(
            ANOMALY_CSV_PATH,
            mode="r",
            encoding="utf-8",
            newline=""
        ) as csv_file:

            csv_reader = csv.DictReader(csv_file)

            anomalies = []

            for row in csv_reader:

                anomaly = {
                    "id": int(row["id"]),
                    "indicator_name": row["indicator_name"],
                    "indicator_code": row["indicator_code"],
                    "source_name": row["source_name"],
                    "period_start": row["period_start"],
                    "period_end": row["period_end"],
                    "value": float(row["value"]),
                    "observation_status": row["observation_status"],
                    "previous_year_exchange_rate": (
                        float(row["previous_year_exchange_rate"])
                        if row["previous_year_exchange_rate"]
                        else None
                    ),
                    "absolute_deviation": float(
                        row["absolute_deviation"]
                    ),
                    "robust_z_score": float(
                        row["robust_z_score"]
                    ),
                    "robust_z_anomaly": (
                        row["robust_z_anomaly"] == "True"
                    ),
                    "iqr_anomaly": (
                        row["iqr_anomaly"] == "True"
                    ),
                    "is_anomaly": (
                        row["is_anomaly"] == "True"
                    )
                }

                anomalies.append(anomaly)

    except (KeyError, ValueError, csv.Error) as error:

        raise HTTPException(
            status_code=500,
            detail=f"Unable to process anomaly records: {error}"
        )

    # STEP 5: Return the records

    response = {
        "total_anomalies": len(anomalies),
        "source_file": "economic_anomalies_flagged.csv",
        "anomalies": anomalies
    }

    return response