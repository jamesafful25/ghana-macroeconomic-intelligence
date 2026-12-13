

from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator
)


ObservationStatus = Literal[
    "Actual",
    "Estimate",
    "Unclassified"
]


class EconomicObservationBase(BaseModel):
    indicator_id: int = Field(gt=0)
    source_id: int = Field(gt=0)
    period_start: date
    period_end: date
    value: Decimal

    observation_status: ObservationStatus = "Unclassified"

    model_config = ConfigDict(str_strip_whitespace=True)

    @model_validator(mode="after")
    def validate_period(self):
        if self.period_end < self.period_start:
            raise ValueError(
                "period_end cannot be earlier than period_start."
            )

        return self


class EconomicObservationCreate(EconomicObservationBase):
    pass


class EconomicObservationUpdate(EconomicObservationBase):
    pass


class EconomicObservationResponse(EconomicObservationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Enriched response for the economic intelligence dashboard.
class EconomicDashboardObservationResponse(BaseModel):
    id: int

    indicator_name: str
    indicator_code: str
    unit: str
    frequency: str

    source_name: str
    source_code: str

    period_start: date
    period_end: date

    value: Decimal
    observation_status: ObservationStatus
