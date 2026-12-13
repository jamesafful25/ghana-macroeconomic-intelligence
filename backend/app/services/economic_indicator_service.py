
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import (
    EconomicIndicator,
    EconomicObservation,
    EconomicDataSource
)

from app.schemas.economic_indicator import (
    EconomicIndicatorCreate,
    EconomicIndicatorUpdate
)


# 1. CREATE an economic indicator
def create_indicator(db: Session, indicator_data: EconomicIndicatorCreate):

    indicator = EconomicIndicator(
        **indicator_data.model_dump()
    )

    db.add(indicator)
    db.commit()
    db.refresh(indicator)

    return indicator


# 2. READ ALL economic indicators
def get_all_indicators(db: Session):

    indicators = db.query(EconomicIndicator).all()

    return indicators


# 3. READ ONE economic indicator
def get_indicator(db: Session, indicator_id: int):

    indicator = db.query(EconomicIndicator).filter(
        EconomicIndicator.id == indicator_id
    ).first()

    return indicator


# 4. UPDATE an economic indicator
def update_indicator(
    db: Session,
    indicator_id: int,
    indicator_data: EconomicIndicatorUpdate
):

    indicator = get_indicator(db, indicator_id)

    if indicator:
        updated_data = indicator_data.model_dump()

        for field, value in updated_data.items():
            setattr(indicator, field, value)

        db.commit()
        db.refresh(indicator)

    return indicator


# 5. DELETE an economic indicator
def delete_indicator(db: Session, indicator_id: int):

    indicator = get_indicator(db, indicator_id)

    if indicator:
        db.delete(indicator)
        db.commit()

    return indicator


# 6. READ indicators with their latest observations
def get_indicators_with_latest_observations(db: Session):

    # STEP 1: Rank observations for each indicator and data source.
    latest_observations = db.query(
        EconomicObservation.id.label("observation_id"),
        EconomicObservation.indicator_id.label("indicator_id"),
        EconomicObservation.source_id.label("source_id"),
        EconomicObservation.period_start.label("period_start"),
        EconomicObservation.period_end.label("period_end"),
        EconomicObservation.value.label("value"),
        EconomicObservation.observation_status.label(
            "observation_status"
        ),
        func.row_number().over(
            partition_by=(
                EconomicObservation.indicator_id,
                EconomicObservation.source_id
            ),
            order_by=(
                EconomicObservation.period_end.desc(),
                EconomicObservation.period_start.desc(),
                EconomicObservation.id.desc()
            )
        ).label("row_number")
    ).subquery()

    # STEP 2: Select indicator and observation details.
    query = db.query(
        EconomicIndicator.id.label("indicator_id"),
        EconomicIndicator.name.label("indicator_name"),
        EconomicIndicator.code.label("indicator_code"),
        EconomicIndicator.unit.label("unit"),
        EconomicIndicator.frequency.label("frequency"),
        EconomicDataSource.name.label("source_name"),
        EconomicDataSource.code.label("source_code"),
        latest_observations.c.observation_id,
        latest_observations.c.period_start,
        latest_observations.c.period_end,
        latest_observations.c.value,
        latest_observations.c.observation_status
    )

    # STEP 3: Join indicators to their latest observations.
    query = query.outerjoin(
        latest_observations,
        (
            EconomicIndicator.id
            == latest_observations.c.indicator_id
        )
        & (latest_observations.c.row_number == 1)
    )

    # STEP 4: Join observations to their data sources.
    query = query.outerjoin(
        EconomicDataSource,
        EconomicDataSource.id
        == latest_observations.c.source_id
    )

    # STEP 5: Retrieve active indicators.
    query = query.filter(
        EconomicIndicator.is_active.is_(True)
    )

    # STEP 6: Sort the results.
    query = query.order_by(
        EconomicIndicator.name.asc(),
        EconomicDataSource.name.asc()
    )

    # STEP 7: Execute the database query.
    results = query.all()

    # STEP 8: Convert database rows into dictionaries.
    indicators = []

    for record in results:
        indicator = dict(record._mapping)
        indicators.append(indicator)

    # STEP 9: Return the results.
    return indicators
