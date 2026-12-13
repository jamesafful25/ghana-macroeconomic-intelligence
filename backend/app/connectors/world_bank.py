
from datetime import date
import time
from decimal import Decimal, ROUND_HALF_UP

import httpx


WORLD_BANK_API_URL = "https://api.worldbank.org/v2"


def fetch_indicator_data(
    indicator_code: str,
    country_code: str = "GHA",
    start_year: int = None,
    end_year: int = None
):
    """
    Retrieve an economic indicator from the World Bank API.

    Retries temporary network failures, timeouts,
    rate limits and server errors.
    """

    # STEP 1: Construct the World Bank API URL.
    url = (
        f"{WORLD_BANK_API_URL}/country/"
        f"{country_code}/indicator/{indicator_code}"
    )

    # STEP 2: Prepare the request parameters.
    params = {
        "format": "json",
        "per_page": 1000
    }

    if start_year is not None:

        if end_year is None:
            end_year = date.today().year

        params["date"] = f"{start_year}:{end_year}"

    # STEP 3: Configure request timeouts.
    timeout = httpx.Timeout(
        connect=15.0,
        read=90.0,
        write=30.0,
        pool=15.0
    )

    observations = []
    page = 1

    # STEP 4: Retrieve all available pages.
    while True:

        params["page"] = page

        max_attempts = 3

        for attempt in range(1, max_attempts + 1):

            try:

                # STEP 5: Send the HTTP request.
                response = httpx.get(
                    url,
                    params=params,
                    timeout=timeout
                )

                # STEP 6: Identify temporary HTTP errors.
                temporary_server_error = (
                    response.status_code in [500, 502, 503, 504]
                )

                rate_limit_error = (
                    response.status_code == 429
                )

                if temporary_server_error or rate_limit_error:

                    if attempt == max_attempts:
                        response.raise_for_status()

                    retry_after = response.headers.get(
                        "Retry-After"
                    )

                    if retry_after:
                        try:
                            wait_seconds = float(retry_after)
                        except ValueError:
                            wait_seconds = 5 * (2 ** (attempt - 1))
                    else:
                        wait_seconds = 5 * (2 ** (attempt - 1))

                    print(
                        f"Temporary World Bank API error for "
                        f"{indicator_code}. "
                        f"HTTP {response.status_code}. "
                        f"Retrying in {wait_seconds} seconds "
                        f"(attempt {attempt}/{max_attempts})."
                    )

                    time.sleep(wait_seconds)
                    continue

                # STEP 7: Raise any other unsuccessful HTTP response.
                response.raise_for_status()

                # Successful response: leave the retry loop.
                break

            except (httpx.TimeoutException, httpx.RequestError) as error:

                if attempt == max_attempts:
                    raise

                wait_seconds = 5 * (2 ** (attempt - 1))

                print(
                    f"World Bank connection problem for "
                    f"{indicator_code}: {error}. "
                    f"Retrying in {wait_seconds} seconds "
                    f"(attempt {attempt}/{max_attempts})."
                )

                time.sleep(wait_seconds)

        else:

            raise RuntimeError(
                f"Unable to retrieve World Bank indicator "
                f"{indicator_code} after {max_attempts} attempts."
            )

        # STEP 8: Convert the successful response to JSON.
        result = response.json()

        if not isinstance(result, list) or len(result) < 2:
            raise ValueError(
                "Unexpected World Bank API response"
            )

        metadata = result[0]
        page_data = result[1]

        # STEP 9: Collect the observations.
        if page_data:
            observations.extend(page_data)

        # STEP 10: Stop when all pages have been retrieved.
        if page >= metadata["pages"]:
            break

        page += 1

    return observations


def transform_indicator_data(
    observations: list,
    indicator_id: int,
    source_id: int
):
    transformed_observations = []

    for observation in observations:

        # 1. Exclude observations without a published value.
        if observation["value"] is None:
            continue

        # 2. Convert the annual year into Python dates.
        year = int(observation["date"])

        period_start = date(year, 1, 1)
        period_end = date(year, 12, 31)

        # 3. Convert the value into Decimal.
        value = Decimal(
            str(observation["value"])
        ).quantize(
            Decimal("0.000001"),
            rounding=ROUND_HALF_UP
        )

        # 4. Read the status supplied by the World Bank.
        raw_status = (
            observation.get("obs_status") or ""
        ).strip().upper()

        # 5. Translate the World Bank status.
        if raw_status == "F":
            observation_status = "Estimate"
        else:
            observation_status = "Unclassified"

        # 6. Build a database-ready record.
        transformed_record = {
            "indicator_id": indicator_id,
            "source_id": source_id,
            "period_start": period_start,
            "period_end": period_end,
            "value": value,
            "observation_status": observation_status
        }

        transformed_observations.append(
            transformed_record
        )

    return transformed_observations
