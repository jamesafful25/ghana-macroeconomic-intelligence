
import httpx
import calendar
import time

from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from app.core.config import FRED_API_KEY


FRED_API_URL = "https://api.stlouisfed.org/fred/series/observations"


def fetch_fred_series_observations(
    series_id: str,
    observation_start: str = None,
    observation_end: str = None
):
    # 1. Check that the API key is available.
    if not FRED_API_KEY:
        raise ValueError("FRED API key is not configured.")

    # 2. Prepare the API request parameters.
    params = {
        "series_id": series_id,
        "api_key": FRED_API_KEY,
        "file_type": "json",
        "limit": 100000,
        "sort_order": "asc"
    }

    if observation_start:
        params["observation_start"] = observation_start

    if observation_end:
        params["observation_end"] = observation_end

    # 3. Send the request to FRED with timeout and retry protection.
    max_attempts = 3

    for attempt in range(1, max_attempts + 1):

        try:
            response = httpx.get(
                FRED_API_URL,
                params=params,
                timeout=httpx.Timeout(
                    120.0,
                    connect=20.0
                )
            )

            response.raise_for_status()

            break

        except (httpx.TimeoutException, httpx.NetworkError):

            if attempt == max_attempts:
                raise

            wait_seconds = 2 ** attempt

            print(
                f"FRED connection attempt {attempt} failed. "
                f"Retrying in {wait_seconds} seconds..."
            )

            time.sleep(wait_seconds)

    # 4. Extract the observations from the response.
    data = response.json()

    raw_observations = data.get("observations", [])

    # 5. Remove observations with missing values.
    observations = []

    for record in raw_observations:

        if record["value"] == ".":
            continue

        observation = {
            "date": record["date"],
            "value": record["value"]
        }

        observations.append(observation)

    return observations


def transform_fred_observations(
    observations: list[dict],
    indicator_id: int,
    source_id: int,
    frequency: str
):
    transformed_observations = []

    for observation in observations:

        observation_date = date.fromisoformat(
            observation["date"]
        )

        # 1. Determine the reporting period.
        if frequency.lower() == "daily":

            period_start = observation_date
            period_end = observation_date

        elif frequency.lower() == "monthly":

            year = observation_date.year
            month = observation_date.month

            period_start = date(year, month, 1)

            last_day = calendar.monthrange(
                year,
                month
            )[1]

            period_end = date(
                year,
                month,
                last_day
            )

        else:
            raise ValueError(
                f"Unsupported FRED frequency: {frequency}"
            )

        # 2. Convert the observation value to Decimal.
        value = Decimal(
            str(observation["value"])
        ).quantize(
            Decimal("0.000001"),
            rounding=ROUND_HALF_UP
        )

        # 3. Prepare the transformed database record.
        transformed_record = {
            "indicator_id": indicator_id,
            "source_id": source_id,
            "period_start": period_start,
            "period_end": period_end,
            "value": value,
            "observation_status": "Actual"
        }

        transformed_observations.append(
            transformed_record
        )

    return transformed_observations
