
import httpx
import logging

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.services.world_bank_service import (
    ingest_world_bank_indicator,
    ingest_world_bank_indicators
)


logger = logging.getLogger(__name__)


# Create the Data Ingestion router.
router = APIRouter(
    prefix="/data-ingestion",
    tags=["Data Ingestion"]
)


# Define the request structure for batch ingestion.
class BatchIngestionRequest(BaseModel):
    indicator_ids: list[int] = Field(min_length=1)
    source_id: int = Field(default=1, gt=0)
    country_code: str = "GHA"


# =====================================================
# 1. MULTIPLE INDICATOR INGESTION
# =====================================================

@router.post("/world-bank/batch")
def ingest_multiple_indicators(
    request: BatchIngestionRequest,
    db: Session = Depends(get_db)
):
    try:
        result = ingest_world_bank_indicators(
            db=db,
            indicator_ids=request.indicator_ids,
            source_id=request.source_id,
            country_code=request.country_code
        )

        response = {
            "total_indicators": len(result),
            "results": result
        }

        return response

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except httpx.HTTPError as error:
        logger.exception("World Bank API request failed")

        raise HTTPException(
            status_code=502,
            detail=f"World Bank API request failed: {str(error)}"
        )

    except Exception as error:
        logger.exception("World Bank ingestion failed")

        raise HTTPException(
            status_code=500,
            detail=f"World Bank ingestion failed: {str(error)}"
        )


# =====================================================
# 2. INDIVIDUAL INDICATOR INGESTION
# =====================================================

@router.post("/world-bank/{indicator_id}")
def ingest_single_indicator(
    indicator_id: int,
    source_id: int = 1,
    country_code: str = "GHA",
    db: Session = Depends(get_db)
):
    try:
        result = ingest_world_bank_indicator(
            db=db,
            indicator_id=indicator_id,
            source_id=source_id,
            country_code=country_code
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except httpx.HTTPError as error:
        logger.exception("World Bank API request failed")

        raise HTTPException(
            status_code=502,
            detail=f"World Bank API request failed: {str(error)}"
        )

    except Exception as error:
        logger.exception("World Bank ingestion failed")

        raise HTTPException(
            status_code=500,
            detail=f"World Bank ingestion failed: {str(error)}"
        )
