

from datetime import date

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status
)

from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.economic_observation import (
    EconomicObservationCreate,
    EconomicObservationUpdate,
    EconomicObservationResponse,
    EconomicDashboardObservationResponse,
    ObservationStatus
)

from app.services import economic_observation_service


router = APIRouter(
    prefix="/observations",
    tags=["Economic Observations"]
)


@router.post(
    "/",
    response_model=EconomicObservationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_observation(
    observation_data: EconomicObservationCreate,
    db: Session = Depends(get_db)
):
    observation = economic_observation_service.create_observation(
        db,
        observation_data
    )

    return observation


@router.get(
    "/",
    response_model=list[EconomicObservationResponse]
)
def get_all_observations(db: Session = Depends(get_db)):
    observations = economic_observation_service.get_all_observations(db)

    return observations


# Retrieve filtered and enriched observations for the dashboard.
@router.get(
    "/dashboard",
    response_model=list[EconomicDashboardObservationResponse]
)
def get_dashboard_observations(
    indicator_code: str | None = None,
    source_name: str | None = None,
    observation_status: ObservationStatus | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    limit: int = Query(default=500, ge=1, le=5000),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    # STEP 1: Validate the requested date range.
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="start_date cannot be later than end_date."
        )

    # STEP 2: Retrieve the filtered observations.
    observations = economic_observation_service.get_dashboard_observations(
        db=db,
        indicator_code=indicator_code,
        source_name=source_name,
        observation_status=observation_status,
        start_date=start_date,
        end_date=end_date,
        limit=limit,
        offset=offset
    )

    # STEP 3: Return the enriched observations.
    return observations


@router.get(
    "/{observation_id}",
    response_model=EconomicObservationResponse
)
def get_observation(
    observation_id: int,
    db: Session = Depends(get_db)
):
    observation = economic_observation_service.get_observation(
        db,
        observation_id
    )

    if not observation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic observation not found"
        )

    return observation


@router.put(
    "/{observation_id}",
    response_model=EconomicObservationResponse
)
def update_observation(
    observation_id: int,
    observation_data: EconomicObservationUpdate,
    db: Session = Depends(get_db)
):
    observation = economic_observation_service.update_observation(
        db,
        observation_id,
        observation_data
    )

    if not observation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic observation not found"
        )

    return observation


@router.delete(
    "/{observation_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_observation(
    observation_id: int,
    db: Session = Depends(get_db)
):
    observation = economic_observation_service.delete_observation(
        db,
        observation_id
    )

    if not observation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic observation not found"
        )

    return None
