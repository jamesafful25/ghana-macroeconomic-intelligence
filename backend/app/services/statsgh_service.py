
from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.economic_indicator import EconomicIndicator
from app.models.economic_data_source import EconomicDataSource

from app.connectors.statsgh import fetch_all_statsgh_observations

from app.services.economic_data_ingestion_service import (
    process_and_save_observations
)

from app.services.economic_data_ingestion_log_service import (
    create_ingestion_log,
    complete_ingestion_log,
    fail_ingestion_log
)


def ingest_statsgh_data(
    db: Session,
    source_id: int = 6,
    country_code: str = "GHA"
):
    """
    Retrieve, transform and save StatsGH economic observations.
    """

    # STEP 1: Validate the StatsGH data source.
    source = db.query(EconomicDataSource).filter(
        EconomicDataSource.id == source_id
    ).first()

    if not source:
        raise ValueError(f"Data source ID {source_id} not found.")

    if source.code != "STATSGH":
        raise ValueError("The supplied data source is not StatsGH.")

    # STEP 2: Retrieve all transformed observations.
    observations = fetch_all_statsgh_observations()

    # STEP 3: Group observations by their indicator code.
    grouped_observations = defaultdict(list)

    for observation in observations:
        indicator_code = observation["indicator_code"]
        grouped_observations[indicator_code].append(observation)

    # STEP 4: Retrieve registered StatsGH indicators.
    indicator_codes = list(grouped_observations.keys())

    indicators = db.query(EconomicIndicator).filter(
        EconomicIndicator.code.in_(indicator_codes)
    ).all()

    indicator_lookup = {
        indicator.code: indicator
        for indicator in indicators
    }

    # STEP 5: Check that every observation has a registered indicator.
    missing_codes = [
        code
        for code in indicator_codes
        if code not in indicator_lookup
    ]

    if missing_codes:
        raise ValueError(
            f"Unregistered StatsGH indicators: {missing_codes}"
        )

    # STEP 6: Process each indicator separately.
    results = []

    for indicator_code, records in grouped_observations.items():

        indicator = indicator_lookup[indicator_code]

        log = None

        try:
            # Start an ingestion log.
            log = create_ingestion_log(
                db=db,
                source_id=source_id,
                indicator_id=indicator.id,
                country_code=country_code
            )

            # Prepare records for the shared ingestion service.
            database_records = []

            for record in records:

                database_record = {
                    "indicator_id": indicator.id,
                    "source_id": source_id,
                    "period_start": record["period_start"],
                    "period_end": record["period_end"],
                    "value": record["value"],
                    "observation_status": record["observation_status"]
                }

                database_records.append(database_record)

            # Validate and save observations.
            save_result = process_and_save_observations(
                db=db,
                observations=database_records
            )

            # Complete the ingestion log.
            complete_ingestion_log(
                db=db,
                log_id=log.id,
                raw_observations=len(records),
                valid_observations=len(database_records),
                inserted=save_result["inserted"],
                updated=save_result["updated"],
                unchanged=save_result["unchanged"]
            )

            results.append({
                "indicator_code": indicator_code,
                "status": "Success",
                "raw_observations": len(records),
                "valid_observations": len(database_records),
                "inserted": save_result["inserted"],
                "updated": save_result["updated"],
                "unchanged": save_result["unchanged"]
            })

        except Exception as error:

            db.rollback()

            if log is not None:
                fail_ingestion_log(
                    db=db,
                    log_id=log.id,
                    error_message=str(error)
                )

            results.append({
                "indicator_code": indicator_code,
                "status": "Failed",
                "error": str(error)
            })

    # STEP 7: Return the complete ingestion summary.
    successful = [
        result for result in results
        if result["status"] == "Success"
    ]

    failed = [
        result for result in results
        if result["status"] == "Failed"
    ]

    summary = {
        "source": source.name,
        "country_code": country_code,
        "total_transformed_observations": len(observations),
        "total_indicators": len(results),
        "successful_indicators": len(successful),
        "failed_indicators": len(failed),
        "inserted": sum(
            result.get("inserted", 0)
            for result in successful
        ),
        "updated": sum(
            result.get("updated", 0)
            for result in successful
        ),
        "unchanged": sum(
            result.get("unchanged", 0)
            for result in successful
        ),
        "results": results
    }

    return summary
