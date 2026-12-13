

from datetime import date

from sqlalchemy.orm import Session

from app.models import (
    EconomicObservation,
    EconomicIndicator,
    EconomicDataSource
)

from app.schemas.economic_observation import (
    EconomicObservationCreate,
    EconomicObservationUpdate
)


def create_observation(
    db: Session,
    observation_data: EconomicObservationCreate
):
    observation = EconomicObservation(
        **observation_data.model_dump()
    )

    db.add(observation)
    db.commit()
    db.refresh(observation)

    return observation


def get_all_observations(db: Session):
    observations = db.query(EconomicObservation).all()

    return observations


# Retrieve enriched and filtered observations for the dashboard.
def get_dashboard_observations(
    db: Session,
    indicator_code: str | None = None,
    source_name: str | None = None,
    observation_status: str | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    limit: int = 500,
    offset: int = 0
):
    # STEP 1: Start the database query.
    query = db.query(
        EconomicObservation.id.label("id"),
        EconomicIndicator.name.label("indicator_name"),
        EconomicIndicator.code.label("indicator_code"),
        EconomicIndicator.unit.label("unit"),
        EconomicIndicator.frequency.label("frequency"),
        EconomicDataSource.name.label("source_name"),
        EconomicDataSource.code.label("source_code"),
        EconomicObservation.period_start.label("period_start"),
        EconomicObservation.period_end.label("period_end"),
        EconomicObservation.value.label("value"),
        EconomicObservation.observation_status.label(
            "observation_status"
        )
    )

    # STEP 2: Join observations to their indicators.
    query = query.join(
        EconomicIndicator,
        EconomicObservation.indicator_id == EconomicIndicator.id
    )

    # STEP 3: Join observations to their data sources.
    query = query.join(
        EconomicDataSource,
        EconomicObservation.source_id == EconomicDataSource.id
    )

    # STEP 4: Filter by indicator code.
    if indicator_code:
        query = query.filter(
            EconomicIndicator.code == indicator_code
        )

    # STEP 5: Filter by data source name.
    if source_name:
        query = query.filter(
            EconomicDataSource.name == source_name
        )

    # STEP 6: Filter by observation status.
    if observation_status:
        query = query.filter(
            EconomicObservation.observation_status == observation_status
        )

    # STEP 7: Filter by date range.
    if start_date:
        query = query.filter(
            EconomicObservation.period_end >= start_date
        )

    if end_date:
        query = query.filter(
            EconomicObservation.period_start <= end_date
        )

    # STEP 8: Sort observations chronologically.
    query = query.order_by(
        EconomicObservation.period_start.asc()
    )

    # STEP 9: Apply pagination.
    query = query.offset(offset).limit(limit)

    # STEP 10: Execute the database query.
    results = query.all()

    # STEP 11: Convert each database row into a dictionary.
    observations = []

    for record in results:
        observation = dict(record._mapping)
        observations.append(observation)

    # STEP 12: Return the enriched observations.
    return observations


def get_observation(db: Session, observation_id: int):
    observation = db.query(EconomicObservation).filter(
        EconomicObservation.id == observation_id
    ).first()

    return observation


def update_observation(
    db: Session,
    observation_id: int,
    observation_data: EconomicObservationUpdate
):
    observation = get_observation(db, observation_id)

    if observation:
        updated_data = observation_data.model_dump()

        for field, value in updated_data.items():
            setattr(observation, field, value)

        db.commit()
        db.refresh(observation)

    return observation


def delete_observation(db: Session, observation_id: int):
    observation = get_observation(db, observation_id)

    if observation:
        db.delete(observation)
        db.commit()

    return observation


def save_observations(db: Session, observations: list):
    inserted = 0
    updated = 0
    unchanged = 0

    if not observations:
        return {
            "inserted": inserted,
            "updated": updated,
            "unchanged": unchanged
        }

    try:
        # 1. Identify the indicators and sources being processed.
        indicator_ids = list({
            item["indicator_id"] for item in observations
        })

        source_ids = list({
            item["source_id"] for item in observations
        })

        # 2. Retrieve existing observations for those indicators and sources.
        existing_records = db.query(EconomicObservation).filter(
            EconomicObservation.indicator_id.in_(indicator_ids),
            EconomicObservation.source_id.in_(source_ids)
        ).all()

        # 3. Build a lookup using each observation's identity.
        existing_lookup = {}

        for record in existing_records:
            key = (
                record.indicator_id,
                record.source_id,
                record.period_start,
                record.period_end
            )

            existing_lookup[key] = record

        # 4. Process each incoming observation.
        for item in observations:
            key = (
                item["indicator_id"],
                item["source_id"],
                item["period_start"],
                item["period_end"]
            )

            incoming_status = item.get(
                "observation_status",
                "Unclassified"
            )

            existing_record = existing_lookup.get(key)

            if existing_record:
                # Compare both the value and observation status.
                value_changed = existing_record.value != item["value"]

                status_changed = (
                    existing_record.observation_status != incoming_status
                )

                if value_changed or status_changed:
                    existing_record.value = item["value"]
                    existing_record.observation_status = incoming_status

                    updated += 1

                else:
                    unchanged += 1

            else:
                # Create a new observation.
                new_record_data = {
                    **item,
                    "observation_status": incoming_status
                }

                new_record = EconomicObservation(**new_record_data)

                db.add(new_record)

                existing_lookup[key] = new_record

                inserted += 1

        # 5. Save all changes in one transaction.
        db.commit()

        return {
            "inserted": inserted,
            "updated": updated,
            "unchanged": unchanged
        }

    except Exception:
        db.rollback()
        raise
