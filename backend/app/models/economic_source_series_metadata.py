
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func
)

from app.database.base import Base


class EconomicSourceSeriesMetadata(Base):
    __tablename__ = "economic_source_series_metadata"

    id = Column(Integer, primary_key=True)

    indicator_id = Column(
        Integer,
        ForeignKey("economic_indicators.id"),
        nullable=False
    )

    source_id = Column(
        Integer,
        ForeignKey("economic_data_sources.id"),
        nullable=False
    )

    country_code = Column(String(3), nullable=False)

    dataset_release = Column(String(50), nullable=False)

    latest_actual_year = Column(Integer, nullable=True)

    retrieved_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    __table_args__ = (
        UniqueConstraint(
            "indicator_id",
            "source_id",
            "country_code",
            "dataset_release",
            name="uq_source_series_metadata_identity"
        ),
    )
