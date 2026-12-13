
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.economic_data_ingestion_log import (
    EconomicDataIngestionLog
)


def create_ingestion_log(
    db: Session,
    source_id: int,
    indicator_id: int,
    country_code: str
):
    log = EconomicDataIngestionLog(
        source_id=source_id,
        indicator_id=indicator_id,
        country_code=country_code,
        status="Running"
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log


def complete_ingestion_log(
    db: Session,
    log_id: int,
    raw_observations: int,
    valid_observations: int,
    inserted: int,
    updated: int,
    unchanged: int
):
    log = db.query(EconomicDataIngestionLog).filter(
        EconomicDataIngestionLog.id == log_id
    ).first()

    if not log:
        raise ValueError(f"Ingestion log ID {log_id} not found.")

    log.status = "Success"
    log.raw_observations = raw_observations
    log.valid_observations = valid_observations
    log.inserted = inserted
    log.updated = updated
    log.unchanged = unchanged
    log.completed_at = datetime.now(timezone.utc).replace(tzinfo=None)

    db.commit()
    db.refresh(log)

    return log


def fail_ingestion_log(
    db: Session,
    log_id: int,
    error_message: str
):
    log = db.query(EconomicDataIngestionLog).filter(
        EconomicDataIngestionLog.id == log_id
    ).first()

    if not log:
        raise ValueError(f"Ingestion log ID {log_id} not found.")

    log.status = "Failed"
    log.error_message = error_message
    log.completed_at = datetime.now(timezone.utc).replace(tzinfo=None)

    db.commit()
    db.refresh(log)

    return log
