# ============================================================
# ECONOMIC INTELLIGENCE PIPELINE SERVICE
# ============================================================

import sys
from pathlib import Path

from sqlalchemy.orm import Session


# STEP 1: MAKE THE PROJECT ROOT AVAILABLE

PROJECT_ROOT = Path(__file__).resolve().parents[3]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# STEP 2: IMPORT EXISTING DATA PREPARATION AND ANALYSIS FUNCTIONS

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

from app.services.economic_intelligence_report_service import (
    generate_economic_intelligence_report_service
)


# STEP 3: COORDINATE THE COMPLETE PIPELINE

def run_economic_intelligence_pipeline(db: Session):

    # 3.1 Prepare economic observations for anomaly detection.

    prepare_anomaly_detection_input()

    # 3.2 Transform the prepared observations.

    prepare_anomaly_detection_data()

    # 3.3 Detect economic anomalies.

    run_economic_anomaly_detection()

    # 3.4 Prepare the economic risk dataset.

    prepare_economic_risk_data()

    # 3.5 Classify economic risks.

    run_economic_risk_indicators()

    # 3.6 Generate the consolidated intelligence report.

    report_result = generate_economic_intelligence_report_service(db)

    # 3.7 Return the complete pipeline result.

    return {
        "success": True,
        "message": "Economic intelligence pipeline completed successfully.",
        "stages_completed": [
            "Anomaly detection input preparation",
            "Anomaly detection data transformation",
            "Economic anomaly detection",
            "Economic risk data preparation",
            "Economic risk classification",
            "Economic intelligence report generation"
        ],
        "report": report_result
    }
