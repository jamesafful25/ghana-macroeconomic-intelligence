from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services import inflation_forecast_service


router = APIRouter(
    prefix="/inflation-forecast",
    tags=["Inflation Forecasting"]
)


@router.get("/")
def get_inflation_forecast_endpoint(
    db: Session = Depends(get_db)
):

    try:

        forecast = (
            inflation_forecast_service.get_inflation_forecast(db)
        )

        return forecast

    except (FileNotFoundError, ValueError) as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )