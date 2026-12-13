
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, func, true
from sqlalchemy.orm import relationship

from app.database.base import Base


class EconomicDataSource(Base):
    __tablename__ = "economic_data_sources"

    id = Column(Integer, primary_key=True)

    name = Column(String(150), nullable=False, unique=True)

    code = Column(String(50), nullable=False, unique=True)

    description = Column(Text, nullable=True)

    website = Column(String(255), nullable=True)

    is_active = Column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False
    )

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
    observations = relationship(
        "EconomicObservation",
        back_populates="data_source"
    )