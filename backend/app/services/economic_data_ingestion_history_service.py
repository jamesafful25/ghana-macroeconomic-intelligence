
from sqlalchemy.orm import Session

from app.models.economic_data_ingestion_log import (
    EconomicDataIngestionLog
)


def get_all_ingestion_logs(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    logs = db.query(EconomicDataIngestionLog).order_by(
        EconomicDataIngestionLog.id.desc()
    ).offset(skip).limit(limit).all()

    return logs


def get_ingestion_log(
    db: Session,
    log_id: int
):
    log = db.query(EconomicDataIngestionLog).filter(
        EconomicDataIngestionLog.id == log_id
    ).first()

    return log


def get_ingestion_logs_by_indicator(
    db: Session,
    indicator_id: int,
    skip: int = 0,
    limit: int = 100
):
    logs = db.query(EconomicDataIngestionLog).filter(
        EconomicDataIngestionLog.indicator_id == indicator_id
    ).order_by(
        EconomicDataIngestionLog.id.desc()
    ).offset(skip).limit(limit).all()

    return logs


def get_ingestion_logs_by_source(
    db: Session,
    source_id: int,
    skip: int = 0,
    limit: int = 100
):
    logs = db.query(EconomicDataIngestionLog).filter(
        EconomicDataIngestionLog.source_id == source_id
    ).order_by(
        EconomicDataIngestionLog.id.desc()
    ).offset(skip).limit(limit).all()

    return logs
