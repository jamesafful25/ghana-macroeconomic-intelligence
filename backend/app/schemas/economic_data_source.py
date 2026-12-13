from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EconomicDataSourceBase(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    code: str = Field(min_length=1, max_length=50)
    description: str | None = None
    website: str | None = Field(default=None, max_length=255)

    model_config = ConfigDict(str_strip_whitespace=True)


class EconomicDataSourceCreate(EconomicDataSourceBase):
    pass


class EconomicDataSourceUpdate(EconomicDataSourceBase):
    pass


class EconomicDataSourceResponse(EconomicDataSourceBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True
    )