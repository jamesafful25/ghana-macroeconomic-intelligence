from app.database.connection import SessionLocal
from app.models import EconomicIndicator


# Step 1: Create a database session
db = SessionLocal()
# Step 2: Query the economic_indicators table
query = db.query(EconomicIndicator)

try:
    # Step 2: Query the economic_indicators table
    query = db.query(EconomicIndicator)

    # Step 3: Filter the query by indicator code
    query = query.filter(EconomicIndicator.code == "CPI")

    # Step 4: Retrieve the first matching record
    indicator = query.first()

    # Step 5: Display the retrieved record
    if indicator:
        print("Economic indicator retrieved successfully!")
        print("ID:", indicator.id)
        print("Name:", indicator.name)
        print("Code:", indicator.code)
        print("Description:", indicator.description)
        print("Unit:", indicator.unit)
        print("Frequency:", indicator.frequency)
    else:
        print("No economic indicator found.")

except Exception as error:
    print("An error occurred:", error)

finally:
    # Step 6: Close the database session
    db.close()