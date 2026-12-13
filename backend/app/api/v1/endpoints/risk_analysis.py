
import csv
from pathlib import Path
from collections import defaultdict

from fastapi import APIRouter, HTTPException


# STEP 1: Configure the API router

router = APIRouter(
    prefix="/risk-analysis",
    tags=["Economic Risk Analysis"]
)


# STEP 2: Locate the existing Python risk assessment output

PROJECT_ROOT = Path(__file__).resolve().parents[5]

RISK_CSV_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "economic_risk_indicators.csv"
)


# STEP 3: Define the risk levels

RISK_LEVELS = [
    "High",
    "Moderate",
    "Low"
]


# STEP 4: Create the endpoint

@router.get("/")
def get_economic_risk_analysis():

    # Check whether the risk assessment file exists.

    if not RISK_CSV_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail="Economic risk assessment records were not found."
        )

    try:

        # STEP 5: Load the saved risk assessment records.

        with open(
            RISK_CSV_PATH,
            mode="r",
            encoding="utf-8",
            newline=""
        ) as csv_file:

            csv_reader = csv.DictReader(csv_file)

            observations = []

            for row in csv_reader:

                observation = {
                    "id": int(row["id"]),
                    "indicator_name": row["indicator_name"],
                    "indicator_code": row["indicator_code"],
                    "source_name": row["source_name"],
                    "period_end": row["period_end"],
                    "value": float(row["value"]),
                    "observation_status": row["observation_status"],
                    "risk_level": row["risk_level"],
                    "is_anomaly": (
                        row["is_anomaly"].strip().lower() == "true"
                    ),
                    "anomaly_warning": row["anomaly_warning"]
                }

                observations.append(observation)


        # STEP 6: Count observations by overall risk level.

        risk_counts = {
            "High": 0,
            "Moderate": 0,
            "Low": 0
        }

        for observation in observations:

            risk_level = observation["risk_level"]

            if risk_level == "High Risk":

                risk_counts["High"] += 1

            elif risk_level == "Moderate Risk":

                risk_counts["Moderate"] += 1

            elif risk_level == "Low Risk":

                risk_counts["Low"] += 1


        # Prepare the overall risk summary.

        risk_summary = []

        for risk_level in RISK_LEVELS:

            risk_summary.append({
                "level": risk_level,
                "count": risk_counts[risk_level]
            })


        # STEP 7: Group observations by economic indicator.

        indicator_groups = defaultdict(list)

        for observation in observations:

            indicator_name = observation["indicator_name"]

            indicator_groups[indicator_name].append(observation)


        indicator_summary = []

        latest_assessments = []

        anomaly_summary = []


        # STEP 8: Calculate results for each indicator.

        for indicator_name, records in indicator_groups.items():

            high_count = 0
            moderate_count = 0
            low_count = 0
            anomaly_count = 0

            for record in records:

                if record["risk_level"] == "High Risk":

                    high_count += 1

                elif record["risk_level"] == "Moderate Risk":

                    moderate_count += 1

                elif record["risk_level"] == "Low Risk":

                    low_count += 1

                if record["is_anomaly"]:

                    anomaly_count += 1


            # Store the historical classification counts.

            indicator_summary.append({
                "indicator": indicator_name,
                "observations": len(records),
                "high": high_count,
                "moderate": moderate_count,
                "low": low_count,
                "anomalies": anomaly_count
            })


            # Find the latest observation for this indicator.

            latest_record = max(
                records,
                key=lambda record: record["period_end"]
            )


            latest_assessments.append({
                "indicator": indicator_name,
                "indicator_code": latest_record["indicator_code"],
                "value": latest_record["value"],
                "year": int(latest_record["period_end"][:4]),
                "risk": latest_record["risk_level"],
                "observation_status": latest_record["observation_status"],
                "source_name": latest_record["source_name"]
            })


            # Store anomaly counts.

            anomaly_summary.append({
                "indicator": indicator_name,
                "observations": len(records),
                "anomalies": anomaly_count
            })


        # STEP 9: Calculate the overall anomaly count.

        total_anomalies = sum(
            1
            for observation in observations
            if observation["is_anomaly"]
        )


        # STEP 10: Prepare the API response.

        response = {

            "total_observations": len(observations),

            "total_anomalies": total_anomalies,

            "risk_summary": risk_summary,

            "indicator_summary": indicator_summary,

            "latest_assessments": latest_assessments,

            "anomaly_summary": anomaly_summary,

            "source_file": "economic_risk_indicators.csv",

            "observation_status": "Unclassified"

        }

        return response


    except (KeyError, ValueError, csv.Error) as error:

        raise HTTPException(
            status_code=500,
            detail=f"Unable to process economic risk records: {error}"
        )
