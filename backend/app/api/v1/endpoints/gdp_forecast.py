
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.services import gdp_forecast_service


router = APIRouter(
    prefix="/gdp-forecast",
    tags=["GDP Forecasting"]
)


# Retrieve Ghana's GDP growth forecast.
@router.get("/")
def get_gdp_forecast_endpoint(
    db: Session = Depends(get_db)
):

    try:

        forecast = gdp_forecast_service.get_gdp_forecast(db)

        return forecast

    except (FileNotFoundError, ValueError) as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
