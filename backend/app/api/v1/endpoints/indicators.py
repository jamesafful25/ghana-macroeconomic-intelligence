
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.economic_indicator import (
    EconomicIndicatorCreate,
    EconomicIndicatorUpdate,
    EconomicIndicatorResponse,
    EconomicIndicatorLatestObservationResponse
)

from app.services import economic_indicator_service


router = APIRouter(
    prefix="/indicators",
    tags=["Economic Indicators"]
)


# 1. CREATE an economic indicator
@router.post(
    "/",
    response_model=EconomicIndicatorResponse,
    status_code=status.HTTP_201_CREATED
)
def create_indicator(
    indicator_data: EconomicIndicatorCreate,
    db: Session = Depends(get_db)
):
    indicator = economic_indicator_service.create_indicator(
        db,
        indicator_data
    )

    return indicator


# 2. READ ALL economic indicators
@router.get(
    "/",
    response_model=list[EconomicIndicatorResponse]
)
def get_all_indicators(
    db: Session = Depends(get_db)
):
    indicators = economic_indicator_service.get_all_indicators(db)

    return indicators


# 3. READ indicators with their latest observations
@router.get(
    "/latest-observations",
    response_model=list[EconomicIndicatorLatestObservationResponse]
)
def get_indicators_with_latest_observations(
    db: Session = Depends(get_db)
):
    indicators = (
        economic_indicator_service
        .get_indicators_with_latest_observations(db)
    )

    return indicators


# 4. READ ONE economic indicator
@router.get(
    "/{indicator_id}",
    response_model=EconomicIndicatorResponse
)
def get_indicator(
    indicator_id: int,
    db: Session = Depends(get_db)
):
    indicator = economic_indicator_service.get_indicator(
        db,
        indicator_id
    )

    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic indicator not found"
        )

    return indicator


# 5. UPDATE an economic indicator
@router.put(
    "/{indicator_id}",
    response_model=EconomicIndicatorResponse
)
def update_indicator(
    indicator_id: int,
    indicator_data: EconomicIndicatorUpdate,
    db: Session = Depends(get_db)
):
    indicator = economic_indicator_service.update_indicator(
        db,
        indicator_id,
        indicator_data
    )

    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic indicator not found"
        )

    return indicator


# 6. DELETE an economic indicator
@router.delete(
    "/{indicator_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_indicator(
    indicator_id: int,
    db: Session = Depends(get_db)
):
    indicator = economic_indicator_service.delete_indicator(
        db,
        indicator_id
    )

    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic indicator not found"
        )

    return None
