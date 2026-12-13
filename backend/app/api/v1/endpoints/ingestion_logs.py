
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.economic_data_ingestion_log import (
    EconomicDataIngestionLogResponse
)

from app.services.economic_data_ingestion_history_service import (
    get_all_ingestion_logs,
    get_ingestion_log,
    get_ingestion_logs_by_indicator,
    get_ingestion_logs_by_source
)


router = APIRouter(
    prefix="/ingestion-logs",
    tags=["Ingestion History"]
)


# 1. Retrieve all ingestion logs.
@router.get("/", response_model=list[EconomicDataIngestionLogResponse])
def read_all_ingestion_logs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    logs = get_all_ingestion_logs(
        db=db,
        skip=skip,
        limit=limit
    )

    return logs


# 2. Retrieve one ingestion log.
@router.get("/{log_id}", response_model=EconomicDataIngestionLogResponse)
def read_ingestion_log(
    log_id: int,
    db: Session = Depends(get_db)
):
    log = get_ingestion_log(
        db=db,
        log_id=log_id
    )

    if not log:
        raise HTTPException(
            status_code=404,
            detail="Ingestion log not found."
        )

    return log


# 3. Retrieve logs for an indicator.
@router.get(
    "/indicator/{indicator_id}",
    response_model=list[EconomicDataIngestionLogResponse]
)
def read_ingestion_logs_by_indicator(
    indicator_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    logs = get_ingestion_logs_by_indicator(
        db=db,
        indicator_id=indicator_id,
        skip=skip,
        limit=limit
    )

    return logs


# 4. Retrieve logs for a data source.
@router.get(
    "/source/{source_id}",
    response_model=list[EconomicDataIngestionLogResponse]
)
def read_ingestion_logs_by_source(
    source_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    logs = get_ingestion_logs_by_source(
        db=db,
        source_id=source_id,
        skip=skip,
        limit=limit
    )

    return logs
