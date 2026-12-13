
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    func
)

from app.database.base import Base


class EconomicDataIngestionLog(Base):
    __tablename__ = "economic_data_ingestion_logs"

    id = Column(Integer, primary_key=True)

    source_id = Column(
        Integer,
        ForeignKey("economic_data_sources.id"),
        nullable=False
    )

    country_code = Column(String(3), nullable=False)

    indicator_id = Column(
        Integer,
        ForeignKey("economic_indicators.id"),
        nullable=False
    )

    status = Column(String(20), nullable=False, default="Running")

    raw_observations = Column(Integer, nullable=False, default=0)
    valid_observations = Column(Integer, nullable=False, default=0)

    inserted = Column(Integer, nullable=False, default=0)
    updated = Column(Integer, nullable=False, default=0)
    unchanged = Column(Integer, nullable=False, default=0)

    error_message = Column(Text, nullable=True)

    started_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    completed_at = Column(DateTime, nullable=True)
