cat > backend/app/api/v1/endpoints/reports.py <<'PY'
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse


router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# STEP 1: Locate the generated PDF report
PROJECT_BACKEND_DIRECTORY = Path(__file__).resolve().parents[4]

REPORT_PDF_PATH = (
    PROJECT_BACKEND_DIRECTORY
    / "ml"
    / "outputs"
    / "ghana_economic_intelligence_report.pdf"
)


# STEP 2: Provide the PDF download endpoint
@router.get("/download")
def download_economic_intelligence_report():

    # Check whether the PDF file exists
    if not REPORT_PDF_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail="Economic intelligence PDF report was not found."
        )

    # Return the PDF as a downloadable file
    return FileResponse(
        path=REPORT_PDF_PATH,
        media_type="application/pdf",
        filename="ghana_economic_intelligence_report.pdf"
    )
PY