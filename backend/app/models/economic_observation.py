
from sqlalchemy import (
    Column,
    Integer,
    Date,
    Numeric,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func
)
from sqlalchemy.orm import relationship
from sqlalchemy import String

from app.database.base import Base


class EconomicObservation(Base):
    __tablename__ = "economic_observations"

    __table_args__ = (
        UniqueConstraint(
            "indicator_id",
            "source_id",
            "period_start",
            "period_end",
            name="uq_economic_observation_identity"
        ),
    )
    id = Column(Integer, primary_key=True)

    indicator_id = Column(
        Integer,
        ForeignKey("economic_indicators.id"),
        nullable=False
    )

    period_start = Column(Date, nullable=False)

    period_end = Column(Date, nullable=False)

    value = Column(Numeric(20, 6), nullable=False)

    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    source_id = Column(
        Integer,
        ForeignKey(
            "economic_data_sources.id",
            name="fk_economic_observations_source_id_economic_data_sources"
        ),
        nullable=False
    )

    indicator = relationship(
        "EconomicIndicator",
        back_populates="observations"
    )

    data_source = relationship(
        "EconomicDataSource",
         back_populates="observations"
    )

    observation_status = Column(
    String(20),
    nullable=False,
    default="Unclassified",
    server_default="Unclassified"
)
