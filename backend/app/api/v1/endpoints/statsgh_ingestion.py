
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
import httpx
import logging

from app.database.connection import get_db
from app.services.statsgh_service import ingest_statsgh_data


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/data-ingestion",
    tags=["StatsGH Data Ingestion"]
)


class StatsGHIngestionRequest(BaseModel):
    source_id: int = 6
    country_code: str = "GHA"


@router.post("/statsgh")
def ingest_statsgh(
    request: StatsGHIngestionRequest,
    db: Session = Depends(get_db)
):
    try:
        result = ingest_statsgh_data(
            db=db,
            source_id=request.source_id,
            country_code=request.country_code
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except httpx.HTTPError as error:
        logger.exception("StatsGH API request failed")

        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve data from StatsGH."
        )

    except Exception:
        logger.exception("Unexpected StatsGH ingestion error")

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred during StatsGH ingestion."
        )
