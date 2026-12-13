
from sqlalchemy.orm import Session

from app.schemas.economic_observation import EconomicObservationCreate
from app.services.economic_observation_service import save_observations


def process_and_save_observations(
    db: Session,
    observations: list[dict]
):
    # STEP 1: Handle an empty batch.
    if not observations:
        return {
            "inserted": 0,
            "updated": 0,
            "unchanged": 0
        }

    # STEP 2: Validate and standardise each observation.
    validated_observations = []

    for observation in observations:
        validated_record = EconomicObservationCreate.model_validate(
            observation
        )

        validated_observations.append(
            validated_record.model_dump()
        )

    # STEP 3: Save the validated observations in MySQL.
    result = save_observations(
        db,
        validated_observations
    )

    return result
