from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.imf_service import ingest_imf_indicators


router = APIRouter(
    prefix="/data-ingestion/imf",
    tags=["IMF Data Ingestion"]
)


class IMFIngestionRequest(BaseModel):
    indicator_ids: list[int] = Field(min_length=1)
    source_id: int = Field(gt=0)
    country_code: str = "GHA"


@router.post("/batch")
def ingest_imf_batch(
    request: IMFIngestionRequest,
    db: Session = Depends(get_db)
):
    try:
        result = ingest_imf_indicators(
            db,
            request.indicator_ids,
            request.source_id,
            request.country_code
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )