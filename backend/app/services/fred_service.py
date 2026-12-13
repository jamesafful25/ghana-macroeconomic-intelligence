
from datetime import timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import (
    EconomicIndicator,
    EconomicDataSource,
    EconomicObservation
)

from app.connectors.fred import (
    fetch_fred_series_observations,
    transform_fred_observations
)

from app.services.economic_data_ingestion_service import (
    process_and_save_observations
)

from app.services.economic_data_ingestion_log_service import (
    create_ingestion_log,
    complete_ingestion_log,
    fail_ingestion_log
)


def ingest_fred_indicators(
    db: Session,
    indicator_ids: list[int],
    source_id: int,
    country_code: str = "USA"
):
    # 1. Validate the selected data source.
    source = db.query(EconomicDataSource).filter(
        EconomicDataSource.id == source_id,
        EconomicDataSource.is_active == True
    ).first()

    if not source:
        raise ValueError(
            "FRED data source not found or inactive."
        )

    if source.code != "FRED":
        raise ValueError(
            "The selected data source is not FRED."
        )

    results = []

    # 2. Process each requested indicator.
    for indicator_id in indicator_ids:

        indicator = db.query(EconomicIndicator).filter(
            EconomicIndicator.id == indicator_id,
            EconomicIndicator.is_active == True
        ).first()

        if not indicator:
            raise ValueError(
                f"Economic indicator {indicator_id} "
                "not found or inactive."
            )

        log = create_ingestion_log(
            db,
            source_id,
            indicator_id,
            country_code
        )

        try:
            # 3. Find the latest observation date already stored.
            latest_observation_date = db.query(
                func.max(EconomicObservation.period_start)
            ).filter(
                EconomicObservation.indicator_id == indicator_id,
                EconomicObservation.source_id == source_id
            ).scalar()

            # 4. Determine when the next FRED request should begin.
            if latest_observation_date:
                observation_start = (
                    latest_observation_date - timedelta(days=30)
                ).isoformat()
            else:
                observation_start = None

            # 5. Retrieve observations from FRED.
            raw_observations = fetch_fred_series_observations(
                indicator.code,
                observation_start=observation_start
            )

            # 6. Transform observations using their registered frequency.
            transformed_observations = transform_fred_observations(
                raw_observations,
                indicator_id,
                source_id,
                indicator.frequency
            )

            # 7. Validate and save observations.
            save_result = process_and_save_observations(
                db,
                transformed_observations
            )

            # 8. Record successful ingestion.
            complete_ingestion_log(
                db,
                log.id,
                len(raw_observations),
                len(transformed_observations),
                save_result["inserted"],
                save_result["updated"],
                save_result["unchanged"]
            )

            results.append({
                "indicator_id": indicator_id,
                "indicator_name": indicator.name,
                "series_code": indicator.code,
                "frequency": indicator.frequency,
                "raw_observations": len(raw_observations),
                "valid_observations": len(transformed_observations),
                **save_result
            })

        except Exception as error:
            db.rollback()

            fail_ingestion_log(
                db,
                log.id,
                str(error)
            )

            raise

    return {
        "source": "FRED",
        "country_code": country_code,
        "total_indicators": len(results),
        "results": results
    }
