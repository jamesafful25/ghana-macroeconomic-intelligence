

import httpx
from collections import Counter

BASE_URL = "https://www.statsgh.com/api/data"

# 1. Inspect currency pairs.
fx_response = httpx.get(
    f"{BASE_URL}/bog-fx-rates",
    timeout=30
)
fx_response.raise_for_status()

fx_rows = fx_response.json()["rows"]

print("\nCURRENCY PAIRS")
print(Counter(row["pair"] for row in fx_rows))

# 2. Inspect Treasury bill maturities.
tbill_response = httpx.get(
    f"{BASE_URL}/treasury-bill-rates",
    timeout=30
)
tbill_response.raise_for_status()

tbill_rows = tbill_response.json()["rows"]

print("\nTREASURY BILL TENORS")
print(Counter(row["tenor_days"] for row in tbill_rows))

# 3. Inspect the available rate fields.
print("\nTREASURY BILL RATE TYPES")
print("Discount rate and interest rate")

# 4. Inspect dataset date coverage.
for name, rows, date_field in [
    ("FX", fx_rows, "rate_date"),
    ("Treasury Bills", tbill_rows, "issue_date")
]:
    dates = [
        row[date_field]
        for row in rows
        if row.get(date_field)
    ]

    print(f"\n{name}")
    print("Earliest:", min(dates))
    print("Latest:", max(dates))
