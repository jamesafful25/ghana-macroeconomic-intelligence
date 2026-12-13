

import httpx

IMF_API_URL = "https://www.imf.org/external/datamapper/api/v1"


def fetch_imf_indicator_data(
    indicator_code: str,
    country_code: str = "GHA"
):
    url = f"{IMF_API_URL}/{indicator_code}/{country_code}"

    response = httpx.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    country_data = (
        data.get("values", {})
        .get(indicator_code, {})
        .get(country_code, {})
    )

    observations = []

    for year, value in country_data.items():
        if value is not None:
            observations.append({
                "year": int(year),
                "value": value
            })

    return observations


def transform_imf_indicator_data(
    observations: list[dict],
    indicator_id: int,
    source_id: int,
    latest_actual_year: int
):
    from datetime import date
    from decimal import Decimal, ROUND_HALF_UP

    if latest_actual_year is None:
        raise ValueError(
            "Cannot classify IMF observations without latest_actual_year metadata."
        )

    transformed_observations = []

    for observation in observations:
        year = observation["year"]

        value = Decimal(
            str(observation["value"])
        ).quantize(
            Decimal("0.000001"),
            rounding=ROUND_HALF_UP
        )

        if year <= latest_actual_year:
            observation_status = "Actual"
        else:
            observation_status = "Estimate"

        transformed_record = {
            "indicator_id": indicator_id,
            "source_id": source_id,
            "period_start": date(year, 1, 1),
            "period_end": date(year, 12, 31),
            "value": value,
            "observation_status": observation_status
        }

        transformed_observations.append(transformed_record)

    return transformed_observations
