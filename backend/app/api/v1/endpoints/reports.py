
# ============================================================
# STEP 1: IMPORT REQUIRED LIBRARIES
# ============================================================

from pathlib import Path

from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.services.economic_intelligence_report_service import (
    generate_economic_intelligence_report_service
)


# ============================================================
# STEP 2: CREATE THE REPORTS ROUTER
# ============================================================

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# ============================================================
# STEP 3: LOCATE THE PROJECT ROOT AND PDF REPORT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[5]

REPORT_PDF_PATH = (
    PROJECT_ROOT
    / "ml"
    / "outputs"
    / "ghana_economic_intelligence_report.pdf"
)


# ============================================================
# STEP 4: CREATE THE REPORT GENERATION ENDPOINT
# ============================================================

@router.post("/generate")
def generate_economic_intelligence_report_endpoint(
    db: Session = Depends(get_db)
):

    try:

        # Call the orchestration service.
        report_result = generate_economic_intelligence_report_service(db)

        # Return the report generation results.
        return report_result

    except Exception as exc:

        # Raise an HTTP 500 error if report generation fails.
        raise HTTPException(
            status_code=500,
            detail="Unable to generate the economic intelligence report."
        ) from exc


# ============================================================
# STEP 5: CREATE THE PDF DOWNLOAD ENDPOINT
# ============================================================

@router.get("/download")
def download_economic_intelligence_report():

    # Check whether the PDF exists.
    if not REPORT_PDF_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail="Economic intelligence PDF report was not found."
        )

    # Send the PDF to the browser.
    return FileResponse(
        path=REPORT_PDF_PATH,
        media_type="application/pdf",
        filename="ghana_economic_intelligence_report.pdf"
    )
