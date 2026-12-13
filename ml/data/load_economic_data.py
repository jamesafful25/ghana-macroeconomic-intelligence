
import sys
from pathlib import Path

import pandas as pd


# 1. Locate the backend folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BACKEND_PATH = PROJECT_ROOT / "backend"

# 2. Make the backend available for imports
sys.path.insert(0, str(BACKEND_PATH))

# 3. Import the existing database connection and models
from app.database.connection import SessionLocal
from app.models.economic_observation import EconomicObservation
from app.models.economic_indicator import EconomicIndicator
from app.models.economic_data_source import EconomicDataSource


def load_economic_observations():

    # 4. Open a database session
    db = SessionLocal()

    try:

        # 5. Select the fields needed for machine learning
        query = (
            db.query(
                EconomicObservation.id,
                EconomicIndicator.name.label("indicator_name"),
                EconomicIndicator.code.label("indicator_code"),
                EconomicDataSource.name.label("source_name"),
                EconomicObservation.period_start,
                EconomicObservation.period_end,
                EconomicObservation.value,
                EconomicObservation.observation_status
            )
            .join(
                EconomicIndicator,
                EconomicObservation.indicator_id == EconomicIndicator.id
            )
            .join(
                EconomicDataSource,
                EconomicObservation.source_id == EconomicDataSource.id
            )
            .order_by(
                EconomicIndicator.name,
                EconomicObservation.period_start
            )
        )

        # 6. Execute the database query
        records = query.all()

        # 7. Convert database records into a Pandas DataFrame
        columns = [
            "id",
            "indicator_name",
            "indicator_code",
            "source_name",
            "period_start",
            "period_end",
            "value",
            "observation_status"
        ]

        dataframe = pd.DataFrame(records, columns=columns)

        # 8. Return the prepared dataset
        return dataframe

    finally:

        # 9. Close the database session
        db.close()


if __name__ == "__main__":

    economic_data = load_economic_observations()

    print("\nECONOMIC DATASET")
    print(economic_data.head(10))

    print("\nDATASET INFORMATION")
    print(economic_data.info())

    print("\nTOTAL OBSERVATIONS")
    print(len(economic_data))

    print("\nINDICATORS")
    print(economic_data["indicator_name"].nunique())
