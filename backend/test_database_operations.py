
from app.database.connection import SessionLocal
from app.models import EconomicIndicator


# Step 1: Create a database session
db = SessionLocal()

try:
    # Step 2: Create an economic indicator object
    indicator = EconomicIndicator(
        name="Inflation",
        code="CPI",
        description="Consumer Price Inflation",
        unit="Percentage",
        frequency="Monthly"
    )

    # Step 3: Add the object to the database session
    db.add(indicator)

    # Step 4: Commit the transaction
    db.commit()

    # Step 5: Refresh the object with database-generated values
    db.refresh(indicator)

    # Step 6: Display the saved record
    print("Economic indicator saved successfully!")
    print("ID:", indicator.id)
    print("Name:", indicator.name)
    print("Code:", indicator.code)

except Exception as error:
    # Roll back the transaction if an error occurs
    db.rollback()
    print("An error occurred:", error)

finally:
    # Close the database session
    db.close()
