from app.database.connection import SessionLocal
from app.models import EconomicIndicator


# Step 1: Create a database session
db = SessionLocal()

try:
    # Step 2: Retrieve all economic indicators
    indicators = db.query(EconomicIndicator).all()

    # Step 3: Check whether any indicators were found
    if indicators:
        print("Economic indicators retrieved successfully!")

        # Step 4: Loop through all retrieved indicators
        for indicator in indicators:
            print("ID:", indicator.id)
            print("Name:", indicator.name)
            print("Code:", indicator.code)
            print("----------------------")

    else:
        print("No economic indicators found.")

except Exception as error:
    print("An error occurred:", error)

finally:
    # Step 5: Close the database session
    db.close()