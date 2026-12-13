
# ============================================================
# STEP 1: IMPORT REQUIRED LIBRARIES AND SERVICES
# ============================================================

import pandas as pd
import sys
from pathlib import Path

from sqlalchemy.orm import Session


# ============================================================
# STEP 1.1: LOCATE THE PROJECT ROOT DIRECTORY
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[3]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ============================================================
# STEP 1.2: IMPORT FORECAST SERVICES
# ============================================================

from app.services.gdp_forecast_service import get_gdp_forecast

from app.services.inflation_forecast_service import (
    get_inflation_forecast
)

from app.services.exchange_rate_forecast_service import (
    get_exchange_rate_forecast
)


# ============================================================
# STEP 1.3: IMPORT MARKDOWN REPORT GENERATOR
# ============================================================

from ml.reports.generate_economic_intelligence_report import (
    build_forecast_snapshot,
    generate_economic_intelligence_report,
    RISK_DATA_FILE,
    ANOMALY_DATA_FILE
)


# ============================================================
# STEP 1.4: IMPORT PDF REPORT GENERATOR
# ============================================================

from ml.reports.generate_economic_intelligence_pdf import (
    generate_pdf_report,
    OUTPUT_FILE as PDF_REPORT_FILE
)


# ============================================================
# STEP 2: ORCHESTRATE ECONOMIC INTELLIGENCE REPORT GENERATION
# ============================================================

def generate_economic_intelligence_report_service(db: Session):

    # --------------------------------------------------------
    # STEP 2.1: RETRIEVE ECONOMIC FORECASTS
    # --------------------------------------------------------

    # Retrieve the GDP forecast.
    gdp_forecast = get_gdp_forecast(db)

    # Retrieve the inflation forecast.
    inflation_forecast = get_inflation_forecast(db)

    # Retrieve the exchange-rate forecast.
    exchange_rate_forecast = get_exchange_rate_forecast(db)


    # --------------------------------------------------------
    # STEP 2.2: COMBINE THE THREE FORECAST RESULTS
    # --------------------------------------------------------

    forecasts = {
        "gdp": gdp_forecast,
        "inflation": inflation_forecast,
        "exchange_rate": exchange_rate_forecast
    }


    # --------------------------------------------------------
    # STEP 2.3: BUILD THE FORECAST SNAPSHOT
    # --------------------------------------------------------

    forecast_snapshot = build_forecast_snapshot(
        forecasts
    )


    # --------------------------------------------------------
    # STEP 2.4: PREPARE THE ECONOMIC ANALYSIS
    # --------------------------------------------------------

    economic_analysis = {

        "forecasts": forecast_snapshot,

        "forecast_evaluation": {

            "gdp": {
                "evaluation_period": gdp_forecast["evaluation_period"],
                "evaluation_metrics": gdp_forecast["evaluation"]
            },

            "inflation": {
                "evaluation_period": inflation_forecast["evaluation_period"],
                "evaluation_metrics": inflation_forecast["evaluation"]
            },

            "exchange_rate": {
                "evaluation_period": exchange_rate_forecast["evaluation_period"],
                "evaluation_metrics": exchange_rate_forecast["evaluation"]
            }
        },

        "exchange_rate_details": {
            "latest_exchange_rate": exchange_rate_forecast["latest_exchange_rate"],
            "predicted_exchange_rate": exchange_rate_forecast["predicted_exchange_rate"],
            "exchange_rate_unit": exchange_rate_forecast["exchange_rate_unit"]
        }
    }


    # --------------------------------------------------------
    # STEP 2.5: LOAD AND PROCESS HISTORICAL RISK DATA
    # --------------------------------------------------------

    risk_data = pd.read_csv(RISK_DATA_FILE)

    # Convert observation dates into datetime values.
    risk_data["period_end"] = pd.to_datetime(
        risk_data["period_end"]
    )

    # Ensure observation values are numeric.
    risk_data["value"] = pd.to_numeric(
        risk_data["value"],
        errors="coerce"
    )

    # Identify the latest risk observation for each indicator.
    latest_risk_observations = (
        risk_data.sort_values("period_end")
        .groupby("indicator_name")
        .tail(1)
        .sort_values("indicator_name")
    )

    # Extract the latest risk observations.
    latest_risk_summary = []

    for _, row in latest_risk_observations.iterrows():

        latest_risk_summary.append({

            "indicator_name": row["indicator_name"],

            "period_end": row["period_end"].strftime("%Y-%m-%d"),

            "value": (
                float(row["value"])
                if pd.notna(row["value"])
                else None
            ),

            "risk_level": row["risk_level"],

            "observation_status": row["observation_status"],

            "source_name": row["source_name"]
        })


    # Calculate the historical risk distribution.
    risk_distribution_data = (
        risk_data.groupby(["indicator_name", "risk_level"])
        .size()
        .reset_index(name="observation_count")
    )

    risk_distribution = []

    for _, row in risk_distribution_data.iterrows():

        risk_distribution.append({

            "indicator_name": row["indicator_name"],

            "risk_level": row["risk_level"],

            "observation_count": int(row["observation_count"])
        })


    # --------------------------------------------------------
    # STEP 2.6: LOAD AND PROCESS HISTORICAL ANOMALY DATA
    # --------------------------------------------------------

    anomaly_data = pd.read_csv(ANOMALY_DATA_FILE)

    # Count flagged observations for each indicator.
    anomaly_counts = (
        anomaly_data.groupby("indicator_name")
        .size()
    )

    anomaly_by_indicator = {

        indicator: int(count)

        for indicator, count in anomaly_counts.items()
    }


    # Count observations flagged by Robust Z-score.
    robust_z_count = int(
        anomaly_data["robust_z_anomaly"].astype(bool).sum()
    )


    # Count observations flagged by the IQR method.
    iqr_count = int(
        anomaly_data["iqr_anomaly"].astype(bool).sum()
    )


    # Count observations flagged by IQR but not Robust Z-score.
    iqr_only_count = int(

        (
            anomaly_data["iqr_anomaly"].astype(bool)
            &
            ~anomaly_data["robust_z_anomaly"].astype(bool)
        ).sum()

    )


    # --------------------------------------------------------
    # STEP 2.7: ADD RISK AND ANOMALY ANALYSIS TO REPORT DATA
    # --------------------------------------------------------

    economic_analysis["risk_analysis"] = {

        "latest_observations": latest_risk_summary,

        "historical_risk_distribution": risk_distribution,

        "observation_status_note": (
            "Preserve the supplied observation status. "
            "Do not relabel Unclassified observations."
        )
    }


    economic_analysis["anomaly_analysis"] = {

        "total_flagged_observations": int(len(anomaly_data)),

        "flagged_observations_by_indicator": anomaly_by_indicator,

        "robust_z_flags": robust_z_count,

        "iqr_flags": iqr_count,

        "iqr_only_flags": iqr_only_count,

        "interpretation_note": (
            "These are statistical anomaly flags, not confirmed "
            "economic crises or data errors."
        )
    }


    # --------------------------------------------------------
    # STEP 2.8: DISABLE AI COMMENTARY FOR AUTOMATED REPORTS
    # --------------------------------------------------------

    # Do not call the OpenAI API during automated report generation.
    # The report generator will include its non-AI commentary notice.

    ai_commentary = None


    # --------------------------------------------------------
    # STEP 2.9: GENERATE THE MARKDOWN ECONOMIC REPORT
    # --------------------------------------------------------

    markdown_report = generate_economic_intelligence_report(
        forecasts=forecasts,
        ai_commentary=ai_commentary
    )


    # --------------------------------------------------------
    # STEP 2.10: CONVERT THE MARKDOWN REPORT INTO PDF
    # --------------------------------------------------------

    generate_pdf_report()


    # --------------------------------------------------------
    # STEP 2.11: RETURN THE REPORT GENERATION RESULTS
    # --------------------------------------------------------

    report_result = {

        "status": "success",

        "message": (
            "Ghana Economic Intelligence Report "
            "generated successfully without AI commentary."
        ),

        "markdown_report": str(markdown_report),

        "pdf_report": str(PDF_REPORT_FILE),

        "forecasts": forecast_snapshot,

        "ai_commentary_included": False,

        "risk_analysis_included": True,

        "anomaly_analysis_included": True
    }

    return report_result
