
from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.services import exchange_rate_forecast_service


# --------------------------------------------------
# STEP 1: CREATE THE API ROUTER
# --------------------------------------------------

router = APIRouter(
    prefix="/exchange-rate-forecast",
    tags=["Exchange Rate Forecasting"]
)


# --------------------------------------------------
# STEP 2: DEFINE THE FORECAST ENDPOINT
# --------------------------------------------------

@router.get("/")
def get_exchange_rate_forecast_endpoint(
    db: Session = Depends(get_db)
):

    try:

        # STEP 3: CALL THE FORECASTING SERVICE

        forecast = (
            exchange_rate_forecast_service.get_exchange_rate_forecast(
                db
            )
        )

        # STEP 4: RETURN THE FORECAST RESULT

        return forecast

    except (FileNotFoundError, ValueError) as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
