
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import (
    EconomicIndicator,
    EconomicDataSource,
    EconomicSourceSeriesMetadata
)


def save_imf_weo_metadata(
    db: Session,
    metadata_records: list[dict],
    country_code: str = "GHA"
):
    """
    Save IMF WEO metadata for economic indicators
    that already exist in the database.
    """

    # 1. Find the active IMF data source.
    source = db.query(EconomicDataSource).filter(
        EconomicDataSource.code == "IMF",
        EconomicDataSource.is_active == True
    ).first()

    if not source:
        raise ValueError("Active IMF data source not found.")

    # 2. Prepare processing counters.
    inserted = 0
    updated = 0
    unchanged = 0
    skipped = 0

    try:
        # 3. Process each metadata record.
        for record in metadata_records:

            series_code = record["series_code"]

            # Find the matching economic indicator.
            indicator = db.query(EconomicIndicator).filter(
                EconomicIndicator.code == series_code,
                EconomicIndicator.is_active == True
            ).first()

            # Skip metadata if the indicator is not registered.
            if not indicator:
                skipped += 1
                continue

            dataset_release = record["dataset_release"]
            latest_actual_year = record["latest_actual_year"]

            # 4. Check whether this metadata record already exists.
            existing_metadata = db.query(
                EconomicSourceSeriesMetadata
            ).filter(
                EconomicSourceSeriesMetadata.indicator_id == indicator.id,
                EconomicSourceSeriesMetadata.source_id == source.id,
                EconomicSourceSeriesMetadata.country_code == country_code,
                EconomicSourceSeriesMetadata.dataset_release == dataset_release
            ).first()

            if not existing_metadata:

                # 5. Insert new metadata.
                metadata = EconomicSourceSeriesMetadata(
                    indicator_id=indicator.id,
                    source_id=source.id,
                    country_code=country_code,
                    dataset_release=dataset_release,
                    latest_actual_year=latest_actual_year
                )

                db.add(metadata)
                inserted += 1

            else:

                # 6. Update metadata only when something has changed.
                if (
                    existing_metadata.latest_actual_year
                    != latest_actual_year
                ):

                    existing_metadata.latest_actual_year = latest_actual_year

                    existing_metadata.retrieved_at = (
                        datetime.now(timezone.utc).replace(tzinfo=None)
                    )

                    updated += 1

                else:
                    unchanged += 1

        # 7. Commit all database changes.
        db.commit()

    except Exception:
        db.rollback()
        raise

    # 8. Return processing results.
    return {
        "source": "IMF",
        "country_code": country_code,
        "total_metadata_records": len(metadata_records),
        "inserted": inserted,
        "updated": updated,
        "unchanged": unchanged,
        "skipped": skipped
    }
