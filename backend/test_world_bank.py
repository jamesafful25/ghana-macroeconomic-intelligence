

from app.connectors.world_bank import (
    fetch_indicator_data,
    transform_indicator_data
)

from app.database.connection import SessionLocal
from app.services.economic_observation_service import save_observations


# STEP 1: Retrieve raw observations from the World Bank.
inflation_data = fetch_indicator_data(
    indicator_code="FP.CPI.TOTL.ZG"
)

print("Raw observations retrieved:", len(inflation_data))


# STEP 2: Transform the raw observations.
database_records = transform_indicator_data(
    observations=inflation_data,
    indicator_id=1,
    source_id=1
)

print("Valid observations:", len(database_records))


# STEP 3: Open a database session.
db = SessionLocal()

try:
    # STEP 4: Save observations into MySQL.
    result = save_observations(
        db,
        database_records
    )

    print("\nDatabase ingestion results:")
    print("Inserted:", result["inserted"])
    print("Updated:", result["updated"])
    print("Unchanged:", result["unchanged"])

finally:
    # STEP 5: Close the database connection.
    db.close()
