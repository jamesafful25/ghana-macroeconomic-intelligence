# ============================================================
# STEP 1: IMPORT REQUIRED LIBRARIES
# ============================================================

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database.connection import get_db

# ============================================================
# STEP 2: MAKE PROJECT ROOT ACCESSIBLE
# ============================================================

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[5]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))


# ============================================================
# STEP 2: IMPORT EXISTING ANALYTICAL FUNCTIONS
# ============================================================

from ml.exploration.anomaly_data_readiness import (
    prepare_anomaly_detection_input
)

from ml.preprocessing.prepare_anomaly_detection_data import (
    prepare_anomaly_detection_data
)

from ml.models.economic_anomaly_detection import (
    run_economic_anomaly_detection
)

from ml.preprocessing.prepare_economic_risk_data import (
    prepare_economic_risk_data
)

from ml.models.economic_risk_indicators import (
    run_economic_risk_indicators
)


# ============================================================
# STEP 3: IMPORT EXISTING FORECAST SERVICES
# ============================================================

from app.services.gdp_forecast_service import (
    get_gdp_forecast
)

from app.services.inflation_forecast_service import (
    get_inflation_forecast
)

from app.services.exchange_rate_forecast_service import (
    get_exchange_rate_forecast
)

# ============================================================
# STEP 2: MAKE PROJECT ROOT ACCESSIBLE
# ============================================================

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[5]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

# ============================================================
# STEP 4: CREATE THE API ROUTER
# ============================================================

router = APIRouter(
    prefix="/analysis",
    tags=["Economic Analysis"]
)

# ============================================================
# STEP 5: RUN THE ECONOMIC ANALYSIS PIPELINE
# ============================================================


@router.post("/run")
def run_economic_analysis(db: Session = Depends(get_db)):

    current_step = "Starting economic analysis"

    try:

        current_step = "Preparing anomaly detection input"
        prepare_anomaly_detection_input()

        current_step = "Preparing anomaly detection data"
        prepare_anomaly_detection_data()

        current_step = "Running economic anomaly detection"
        run_economic_anomaly_detection()

        current_step = "Preparing economic risk data"
        prepare_economic_risk_data()

        current_step = "Calculating economic risk indicators"
        run_economic_risk_indicators()

        current_step = "Generating GDP forecast"
        gdp_forecast = get_gdp_forecast(db)

        current_step = "Generating inflation forecast"
        inflation_forecast = get_inflation_forecast(db)

        current_step = "Generating exchange rate forecast"
        exchange_rate_forecast = get_exchange_rate_forecast(db)

        return {
            "status": "success",
            "message": "Economic analysis completed successfully.",
            "completed_steps": [
                "Anomaly input preparation",
                "Anomaly data preparation",
                "Anomaly detection",
                "Risk data preparation",
                "Risk indicator calculation",
                "GDP forecasting",
                "Inflation forecasting",
                "Exchange rate forecasting"
            ],
            "forecasts": {
                "gdp": gdp_forecast,
                "inflation": inflation_forecast,
                "exchange_rate": exchange_rate_forecast
            }
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail={
                "failed_step": current_step,
                "error": str(error)
            }
        ) from error
