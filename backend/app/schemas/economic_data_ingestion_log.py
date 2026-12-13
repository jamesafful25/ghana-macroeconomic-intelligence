
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class EconomicDataIngestionLogResponse(BaseModel):
    id: int
    source_id: int
    country_code: str
    indicator_id: int
    status: str

    raw_observations: int
    valid_observations: int

    inserted: int
    updated: int
    unchanged: int

    error_message: str | None

    started_at: datetime
    completed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
