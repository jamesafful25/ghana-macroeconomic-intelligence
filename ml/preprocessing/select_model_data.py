
from datetime import date

import pandas as pd

from ml.preprocessing.prepare_economic_data import (
    prepare_economic_data
)


def select_model_data(
    economic_data: pd.DataFrame,
    indicator_code: str,
    source_name: str,
    include_unclassified: bool = False
):
    """
    Select observations suitable for an initial ML dataset.

    Actual observations are included by default.
    Unclassified observations can be included explicitly.
    Estimates are excluded.
    Future observations are excluded.
    """

    # STEP 1: Select one indicator from one provider.
    selected_data = economic_data[
        (economic_data["indicator_code"] == indicator_code)
        & (economic_data["source_name"] == source_name)
    ].copy()

    # STEP 2: Determine which observation statuses are permitted.
    eligible_statuses = ["Actual"]

    if include_unclassified:
        eligible_statuses.append("Unclassified")

    # STEP 3: Keep only permitted observation statuses.
    selected_data = selected_data[
        selected_data["observation_status"].isin(
            eligible_statuses
        )
    ].copy()

    # STEP 4: Exclude observations ending in the future.
    today = pd.Timestamp(date.today())

    selected_data = selected_data[
        selected_data["period_end"] <= today
    ].copy()

    # STEP 5: Sort the observations chronologically.
    selected_data = selected_data.sort_values(
        "period_start"
    ).reset_index(drop=True)

    return selected_data


if __name__ == "__main__":

    # Load and prepare the complete economic dataset.
    economic_data = prepare_economic_data()

    # Select Ghana's World Bank GDP growth observations.
    model_data = select_model_data(
        economic_data=economic_data,
        indicator_code="NY.GDP.MKTP.KD.ZG",
        source_name="World Bank",
        include_unclassified=True
    )

    print("\nSELECTED ML DATASET")
    print(model_data.head(10))

    print("\nDATASET SUMMARY")
    print("Total observations:", len(model_data))

    print("\nOBSERVATION STATUS")
    print(model_data["observation_status"].value_counts())

    print("\nDATE COVERAGE")
    if not model_data.empty:
        print("First observation:", model_data["period_start"].min())
        print("Latest observation:", model_data["period_start"].max())

    print("\nNUMERICAL SUMMARY")
    print(model_data["value"].describe())
