
from sqlalchemy.orm import Session

from app.models import (
    EconomicIndicator,
    EconomicDataSource,
    EconomicSourceSeriesMetadata
)

from app.connectors.imf import (
    fetch_imf_indicator_data,
    transform_imf_indicator_data
)

from app.services.economic_data_ingestion_service import (
    process_and_save_observations
)

from app.services.economic_data_ingestion_log_service import (
    create_ingestion_log,
    complete_ingestion_log,
    fail_ingestion_log
)


def ingest_imf_indicators(
    db: Session,
    indicator_ids: list[int],
    source_id: int,
    country_code: str = "GHA"
):
    # 1. Validate the selected data source.
    source = db.query(EconomicDataSource).filter(
        EconomicDataSource.id == source_id,
        EconomicDataSource.is_active == True
    ).first()

    if not source:
        raise ValueError("IMF data source not found or inactive.")

    if source.code != "IMF":
        raise ValueError("The selected data source is not IMF.")

    results = []

    # 2. Process each requested indicator.
    for indicator_id in indicator_ids:

        indicator = db.query(EconomicIndicator).filter(
            EconomicIndicator.id == indicator_id,
            EconomicIndicator.is_active == True
        ).first()

        if not indicator:
            raise ValueError(
                f"Economic indicator {indicator_id} not found or inactive."
            )

        log = create_ingestion_log(
            db,
            source_id,
            indicator_id,
            country_code
        )

        try:
            # 3. Retrieve the latest available IMF metadata.
            metadata = db.query(EconomicSourceSeriesMetadata).filter(
                EconomicSourceSeriesMetadata.indicator_id == indicator_id,
                EconomicSourceSeriesMetadata.source_id == source_id,
                EconomicSourceSeriesMetadata.country_code == country_code
            ).order_by(
                EconomicSourceSeriesMetadata.retrieved_at.desc()
            ).first()

            if not metadata:
                raise ValueError(
                    f"IMF metadata not found for indicator {indicator.code}."
                )

            latest_actual_year = metadata.latest_actual_year

            if latest_actual_year is None:
                raise ValueError(
                    f"Latest actual year is unavailable for IMF indicator "
                    f"{indicator.code}."
                )

            # 4. Retrieve raw observations from the IMF API.
            raw_observations = fetch_imf_indicator_data(
                indicator.code,
                country_code
            )

            # 5. Transform and classify the observations.
            transformed_observations = transform_imf_indicator_data(
                raw_observations,
                indicator_id,
                source_id,
                latest_actual_year
            )

            # 6. Validate and save the observations.
            save_result = process_and_save_observations(
                db,
                transformed_observations
            )

            # 7. Record successful ingestion.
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
                "latest_actual_year": latest_actual_year,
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
        "source": "IMF",
        "country_code": country_code,
        "total_indicators": len(results),
        "results": results
    }
