
from app.database.connection import SessionLocal
from app.services.world_bank_service import ingest_world_bank_indicator


# STEP 1: Open a database session.
db = SessionLocal()

try:
    # STEP 2: Execute the complete ingestion workflow.
    result = ingest_world_bank_indicator(
        db=db,
        indicator_code="FP.CPI.TOTL.ZG",
        indicator_id=1,
        source_id=1,
        country_code="GHA"
    )

    # STEP 3: Display the ingestion summary.
    print("\nWorld Bank ingestion summary:")

    for key, value in result.items():
        print(f"{key}: {value}")

finally:
    # STEP 4: Close the database session.
    db.close()
