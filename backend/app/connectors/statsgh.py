
import httpx
import time

from datetime import date
from decimal import Decimal, ROUND_HALF_UP


BASE_URL = "https://www.statsgh.com/api/data"

DATASETS = {
    "fx": "bog-fx-rates",
    "treasury_bills": "treasury-bill-rates",
    "policy_rate": "policy-rate",
    "interbank_rate": "interbank-rate"
}


def fetch_statsgh_dataset(dataset_name: str):
    """
    Retrieve one dataset from the StatsGH Data Vault API.

    Retry temporary connection failures and server errors
    up to three times before raising the final exception.
    """

    if dataset_name not in DATASETS:
        raise ValueError(f"Unknown StatsGH dataset: {dataset_name}")

    endpoint = DATASETS[dataset_name]
    url = f"{BASE_URL}/{endpoint}"

    for attempt in range(1, 4):

        try:
            response = httpx.get(
                url,
                timeout=60
            )

            response.raise_for_status()

            data = response.json()

            rows = data.get("rows")

            if not isinstance(rows, list):
                raise ValueError(
                    f"Invalid response structure for dataset: {endpoint}"
                )

            return rows

        except httpx.TransportError:

            if attempt == 3:
                raise

            print(
                f"StatsGH connection failed for {endpoint}. "
                f"Retrying ({attempt}/3)..."
            )

            time.sleep(2)

        except httpx.HTTPStatusError as error:

            status_code = error.response.status_code

            if status_code != 429 and status_code < 500:
                raise

            if attempt == 3:
                raise

            print(
                f"StatsGH returned HTTP {status_code} for {endpoint}. "
                f"Retrying ({attempt}/3)..."
            )

            time.sleep(2)


def create_observation(indicator_code: str, observation_date: str, value):
    """
    Convert one source value into a standard observation record.
    """

    if value is None:
        return None

    numeric_value = Decimal(str(value)).quantize(
        Decimal("0.000001"),
        rounding=ROUND_HALF_UP
    )

    period = date.fromisoformat(observation_date)

    return {
        "indicator_code": indicator_code,
        "period_start": period,
        "period_end": period,
        "value": numeric_value,
        "observation_status": "Actual"
    }


def transform_fx_data(rows: list[dict]):
    """
    Transform buying, selling and mid rates for all currency pairs.
    """

    observations = []

    for row in rows:

        pair = row["pair"]
        observation_date = row["rate_date"]

        measures = {
            "BUYING": row.get("buying"),
            "SELLING": row.get("selling"),
            "MID": row.get("mid")
        }

        for measure, value in measures.items():

            indicator_code = f"STATSGH_FX_{pair}_{measure}"

            observation = create_observation(
                indicator_code,
                observation_date,
                value
            )

            if observation is not None:
                observations.append(observation)

    return observations


def transform_treasury_bill_data(rows: list[dict]):
    """
    Transform Treasury bill discount and interest rates.
    """

    observations = []

    for row in rows:

        tenor = int(row["tenor_days"])

        if tenor not in [91, 182, 364]:
            raise ValueError(
                f"Unregistered Treasury bill tenor: {tenor}"
            )

        observation_date = row["issue_date"]

        measures = {
            "DISCOUNT_RATE": row.get("discount_rate"),
            "INTEREST_RATE": row.get("interest_rate")
        }

        for measure, value in measures.items():

            indicator_code = (
                f"STATSGH_TBILL_{tenor}D_{measure}"
            )

            observation = create_observation(
                indicator_code,
                observation_date,
                value
            )

            if observation is not None:
                observations.append(observation)

    return observations


def transform_policy_rate_data(rows: list[dict]):
    """
    Transform Bank of Ghana policy rate observations.
    """

    observations = []

    for row in rows:

        observation = create_observation(
            "STATSGH_POLICY_RATE",
            row["effective_date"],
            row.get("rate")
        )

        if observation is not None:
            observations.append(observation)

    return observations


def transform_interbank_rate_data(rows: list[dict]):
    """
    Transform interbank interest rate observations.
    """

    observations = []

    for row in rows:

        observation = create_observation(
            "STATSGH_INTERBANK_RATE",
            row["rate_date"],
            row.get("rate")
        )

        if observation is not None:
            observations.append(observation)

    return observations


def fetch_all_statsgh_observations():
    """
    Retrieve and transform all four StatsGH datasets.
    """

    fx_rows = fetch_statsgh_dataset("fx")

    treasury_rows = fetch_statsgh_dataset("treasury_bills")

    policy_rows = fetch_statsgh_dataset("policy_rate")

    interbank_rows = fetch_statsgh_dataset("interbank_rate")

    observations = []

    observations.extend(
        transform_fx_data(fx_rows)
    )

    observations.extend(
        transform_treasury_bill_data(treasury_rows)
    )

    observations.extend(
        transform_policy_rate_data(policy_rows)
    )

    observations.extend(
        transform_interbank_rate_data(interbank_rows)
    )

    return observations
