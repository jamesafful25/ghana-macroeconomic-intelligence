
import httpx


API_URL = "http://127.0.0.1:8000/api/v1/indicators/"


# 1. Define the 19 currency pairs
currency_pairs = [
    "AUDGHS", "CADGHS", "CHFGHS", "CNYGHS", "DKKGHS",
    "EURGHS", "GBPGHS", "GHSGMD", "GHSMRO", "GHSNGN",
    "GHSSLL", "GHSXOF", "JPYGHS", "NOKGHS", "NZDGHS",
    "SEKGHS", "USDGHS", "WAUGHS", "ZARGHS"
]


indicators = []


# 2. Generate buying, selling and mid-rate indicators
for pair in currency_pairs:

    for measure in ["BUYING", "SELLING", "MID"]:

        indicators.append({
            "name": f"StatsGH {pair} {measure.title()} Exchange Rate",
            "code": f"STATSGH_FX_{pair}_{measure}",
            "description": (
                f"{measure.title()} exchange rate for {pair}. "
                "Original publisher: Bank of Ghana. "
                "Retrieved through StatsGH."
            ),
            "unit": "Source-quoted exchange-rate value",
            "frequency": "Daily"
        })


# 3. Generate Treasury bill indicators
for tenor in [91, 182, 364]:

    for measure in ["DISCOUNT_RATE", "INTEREST_RATE"]:

        indicators.append({
            "name": (
                f"StatsGH {tenor}-Day Treasury Bill "
                f"{measure.replace('_', ' ').title()}"
            ),
            "code": f"STATSGH_TBILL_{tenor}D_{measure}",
            "description": (
                f"{measure.replace('_', ' ').title()} for "
                f"{tenor}-day Ghana Treasury bills. "
                "Original publisher: Bank of Ghana. "
                "Retrieved through StatsGH."
            ),
            "unit": "Percentage",
            "frequency": "Irregular"
        })


# 4. Add the policy rate and interbank rate
indicators.extend([
    {
        "name": "StatsGH Bank of Ghana Policy Rate",
        "code": "STATSGH_POLICY_RATE",
        "description": (
            "Bank of Ghana monetary policy rate. "
            "Retrieved through StatsGH."
        ),
        "unit": "Percentage",
        "frequency": "Irregular"
    },
    {
        "name": "StatsGH Interbank Interest Rate",
        "code": "STATSGH_INTERBANK_RATE",
        "description": (
            "Ghana interbank interest rate. "
            "Original publisher: Bank of Ghana. "
            "Retrieved through StatsGH."
        ),
        "unit": "Percentage",
        "frequency": "Daily"
    }
])


# 5. Retrieve existing indicators
with httpx.Client(timeout=30) as client:

    response = client.get(API_URL)
    response.raise_for_status()

    existing_indicators = response.json()

    existing_codes = {
        item["code"]
        for item in existing_indicators
    }

    created_count = 0
    skipped_count = 0
    failed_count = 0

    # 6. Register missing indicators
    for indicator in indicators:

        code = indicator["code"]

        if code in existing_codes:
            skipped_count += 1
            print(f"ALREADY EXISTS: {code}")
            continue

        try:
            response = client.post(
                API_URL,
                json=indicator
            )

            response.raise_for_status()

            created_count += 1
            existing_codes.add(code)

            print(f"CREATED: {code}")

        except httpx.HTTPError as error:
            failed_count += 1
            print(f"FAILED: {code} - {error}")

            if response is not None:
                print(response.text)


# 7. Display summary
print("\nSTATSGH REGISTRATION SUMMARY")
print("----------------------------")
print(f"Prepared: {len(indicators)}")
print(f"Created: {created_count}")
print(f"Already existed: {skipped_count}")
print(f"Failed: {failed_count}")
