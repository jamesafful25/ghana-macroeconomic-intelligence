from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.fred_service import ingest_fred_indicators
import logging

logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/data-ingestion/fred",
    tags=["FRED Data Ingestion"]
)


class FREDIngestionRequest(BaseModel):
    indicator_ids: list[int] = Field(..., min_length=1)
    source_id: int
    country_code: str = "USA"


@router.post("/batch")
def ingest_fred_batch(
    request: FREDIngestionRequest,
    db: Session = Depends(get_db)
):
    try:
        result = ingest_fred_indicators(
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

    except Exception:
        logger.exception("FRED data ingestion failed")

        raise HTTPException(
            status_code=500,
            detail="FRED data ingestion failed. Check the server logs."
        )
