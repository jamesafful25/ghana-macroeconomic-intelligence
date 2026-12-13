
from app.database.connection import SessionLocal

from app.connectors.imf_weo_metadata import fetch_imf_weo_metadata

from app.services.economic_source_series_metadata_service import (
    save_imf_weo_metadata
)


# 1. Create a database session.
db = SessionLocal()

try:

    # 2. Extract metadata from the IMF WEO workbook.
    metadata_records = fetch_imf_weo_metadata("Ghana")

    # 3. Save matching metadata in MySQL.
    result = save_imf_weo_metadata(
        db=db,
        metadata_records=metadata_records,
        country_code="GHA"
    )

    # 4. Display the results.
    print("\nIMF WEO METADATA DATABASE INGESTION")
    print("=" * 55)

    for key, value in result.items():
        print(f"{key}: {value}")

finally:

    # 5. Close the database session.
    db.close()
