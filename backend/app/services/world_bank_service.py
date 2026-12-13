

from datetime import date, timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import (
    EconomicIndicator,
    EconomicDataSource,
    EconomicObservation
)

from app.connectors.world_bank import (
    fetch_indicator_data,
    transform_indicator_data
)

from app.services.economic_data_ingestion_service import (
    process_and_save_observations
)

from app.services.economic_data_ingestion_log_service import (
    create_ingestion_log,
    complete_ingestion_log,
    fail_ingestion_log
)


def ingest_world_bank_indicators(
    db: Session,
    indicator_ids: list[int],
    source_id: int,
    country_code: str = "GHA"
):
    # 1. Validate the data source.
    source = db.query(EconomicDataSource).filter(
        EconomicDataSource.id == source_id
    ).first()

    if not source:
        raise ValueError(
            f"Data source ID {source_id} does not exist."
        )

    # 2. Validate the requested indicators.
    if not indicator_ids:
        raise ValueError(
            "At least one indicator ID is required."
        )

    indicators = db.query(EconomicIndicator).filter(
        EconomicIndicator.id.in_(indicator_ids)
    ).all()

    indicator_lookup = {
        indicator.id: indicator
        for indicator in indicators
    }

    missing_ids = [
        indicator_id
        for indicator_id in indicator_ids
        if indicator_id not in indicator_lookup
    ]

    if missing_ids:
        raise ValueError(
            f"Indicator IDs not found: {missing_ids}"
        )

    results = []

    # 3. Process each indicator.
    for indicator_id in indicator_ids:

        indicator = indicator_lookup[indicator_id]

        ingestion_log = create_ingestion_log(
            db=db,
            source_id=source.id,
            indicator_id=indicator.id,
            country_code=country_code
        )

        try:
            # 4. Find the latest observation already stored.
            latest_observation_date = db.query(
                func.max(EconomicObservation.period_start)
            ).filter(
                EconomicObservation.indicator_id == indicator.id,
                EconomicObservation.source_id == source.id
            ).scalar()

            # 5. Calculate the incremental starting year.
            if latest_observation_date:
                start_year = (
                    latest_observation_date.year - 2
                )
            else:
                start_year = None

            # 6. Retrieve observations from the World Bank.
            raw_observations = fetch_indicator_data(
                indicator_code=indicator.code,
                country_code=country_code,
                start_year=start_year,
                end_year=date.today().year
            )

            # 7. Transform the retrieved observations.
            transformed_observations = transform_indicator_data(
                observations=raw_observations,
                indicator_id=indicator.id,
                source_id=source.id
            )

            # 8. Validate and save observations.
            ingestion_result = process_and_save_observations(
                db,
                transformed_observations
            )

            # 9. Complete the ingestion history record.
            complete_ingestion_log(
                db=db,
                log_id=ingestion_log.id,
                raw_observations=len(raw_observations),
                valid_observations=len(transformed_observations),
                inserted=ingestion_result["inserted"],
                updated=ingestion_result["updated"],
                unchanged=ingestion_result["unchanged"]
            )

            results.append({
                "indicator_id": indicator.id,
                "indicator_name": indicator.name,
                "indicator_code": indicator.code,
                "country_code": country_code,
                "raw_observations": len(raw_observations),
                "valid_observations": len(transformed_observations),
                **ingestion_result
            })

        except Exception as error:
            db.rollback()

            fail_ingestion_log(
                db=db,
                log_id=ingestion_log.id,
                error_message=str(error)
            )

            raise

    return results


def ingest_world_bank_indicator(
    db: Session,
    indicator_id: int,
    source_id: int,
    country_code: str = "GHA"
):
    results = ingest_world_bank_indicators(
        db=db,
        indicator_ids=[indicator_id],
        source_id=source_id,
        country_code=country_code
    )

    return results[0]
