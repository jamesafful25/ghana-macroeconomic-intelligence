
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.economic_observation import ObservationStatus


# 1. Base schema for economic indicators
class EconomicIndicatorBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    code: str = Field(min_length=1, max_length=50)
    description: str | None = None
    unit: str = Field(min_length=1, max_length=50)
    frequency: str = Field(min_length=1, max_length=20)

    model_config = ConfigDict(str_strip_whitespace=True)


# 2. Schema for creating an indicator
class EconomicIndicatorCreate(EconomicIndicatorBase):
    pass


# 3. Schema for updating an indicator
class EconomicIndicatorUpdate(EconomicIndicatorBase):
    pass


# 4. Schema for returning an individual indicator
class EconomicIndicatorResponse(EconomicIndicatorBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True
    )


# 5. Schema for indicators with their latest observations
class EconomicIndicatorLatestObservationResponse(BaseModel):

    indicator_id: int
    indicator_name: str
    indicator_code: str
    unit: str
    frequency: str

    source_name: str | None = None
    source_code: str | None = None

    observation_id: int | None = None
    period_start: date | None = None
    period_end: date | None = None
    value: Decimal | None = None

    observation_status: ObservationStatus | None = None
