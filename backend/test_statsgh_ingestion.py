
from app.database.connection import SessionLocal

from app.services.statsgh_service import ingest_statsgh_data


# STEP 1: Open a database session.
db = SessionLocal()

try:

    # STEP 2: Execute the StatsGH ingestion workflow.
    result = ingest_statsgh_data(
        db=db,
        source_id=6,
        country_code="GHA"
    )

    # STEP 3: Display the overall ingestion summary.
    print("\nSTATSGH DATABASE INGESTION SUMMARY")
    print("----------------------------------")

    for key, value in result.items():

        if key != "results":
            print(f"{key}: {value}")

    # STEP 4: Display indicator-level results.
    print("\nINDICATOR RESULTS")
    print("-----------------")

    for item in result["results"]:
        print(item)

finally:

    # STEP 5: Close the database session.
    db.close()
