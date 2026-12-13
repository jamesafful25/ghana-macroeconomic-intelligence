
from pathlib import Path

import pandas as pd

from ml.preprocessing.prepare_economic_data import prepare_economic_data


# 1. Define the economic series required for the model

SERIES = [
    {
        "indicator_code": "NY.GDP.MKTP.KD.ZG",
        "source_name": "World Bank",
        "column": "gdp_growth",
        "statuses": ["Unclassified", "Actual"],
    },
    {
        "indicator_code": "FP.CPI.TOTL.ZG",
        "source_name": "World Bank",
        "column": "inflation",
        "statuses": ["Unclassified", "Actual"],
    },
    {
        "indicator_code": "PA.NUS.FCRF",
        "source_name": "World Bank",
        "column": "official_exchange_rate",
        "statuses": ["Unclassified", "Actual"],
    },
    {
        "indicator_code": "NE.EXP.GNFS.ZS",
        "source_name": "World Bank",
        "column": "exports_pct_gdp",
        "statuses": ["Unclassified", "Actual"],
    },
    {
        "indicator_code": "NE.IMP.GNFS.ZS",
        "source_name": "World Bank",
        "column": "imports_pct_gdp",
        "statuses": ["Unclassified", "Actual"],
    },
    {
        "indicator_code": "BCA_NGDPD",
        "source_name": "International Monetary Fund",
        "column": "current_account_balance_pct_gdp",
        "statuses": ["Actual"],
    },
    {
        "indicator_code": "GGXWDG_NGDP",
        "source_name": "International Monetary Fund",
        "column": "government_debt_pct_gdp",
        "statuses": ["Actual"],
    },
    {
        "indicator_code": "GGXCNL_NGDP",
        "source_name": "International Monetary Fund",
        "column": "government_net_lending_pct_gdp",
        "statuses": ["Actual"],
    },
]


START_YEAR = 1990
END_YEAR = 2024


def prepare_gdp_driver_model_data():

    # 2. Load the prepared economic observations

    economic_data = prepare_economic_data()

    # 3. Prepare a list to hold the selected series

    selected_series = []

    # 4. Process each economic series

    for series in SERIES:

        selected = economic_data[
            (
                economic_data["indicator_code"]
                == series["indicator_code"]
            )
            &
            (
                economic_data["source_name"]
                == series["source_name"]
            )
            &
            (
                economic_data["observation_status"].isin(
                    series["statuses"]
                )
            )
        ].copy()

        # 5. Extract the calendar year

        selected["year"] = selected["period_start"].dt.year

        # 6. Restrict observations to 1990–2024

        selected = selected[
            (selected["year"] >= START_YEAR)
            &
            (selected["year"] <= END_YEAR)
        ]

        # 7. Check for duplicate annual observations

        duplicate_years = selected[
            selected.duplicated(subset=["year"], keep=False)
        ]

        if not duplicate_years.empty:
            raise ValueError(
                f"Duplicate years found for {series['column']}"
            )

        # 8. Retain the value and its provenance

        selected = selected[
            [
                "year",
                "value",
                "observation_status",
                "source_name",
            ]
        ]

        selected = selected.rename(
            columns={
                "value": series["column"],
                "observation_status": (
                    series["column"] + "_status"
                ),
                "source_name": (
                    series["column"] + "_source"
                ),
            }
        )

        selected_series.append(selected)

    # 9. Merge all eight series using calendar year

    model_data = selected_series[0]

    for selected in selected_series[1:]:
        model_data = model_data.merge(
            selected,
            on="year",
            how="outer",
        )

    # 10. Sort observations chronologically

    model_data = model_data.sort_values(
        "year"
    ).reset_index(drop=True)

    # 11. Identify the eight modelling variables

    value_columns = [
        series["column"] for series in SERIES
    ]

    # 12. Keep only years with complete economic data

    complete_model_data = model_data.dropna(
        subset=value_columns
    ).copy()

    # 13. Check that the resulting dataset is complete

    if complete_model_data[value_columns].isnull().any().any():
        raise ValueError(
            "Missing values remain in the modelling dataset."
        )

    if complete_model_data.empty:
        raise ValueError(
            "No complete annual observations were found."
        )

    # 14. Save the modelling dataset

    output_directory = Path("ml/outputs")
    output_directory.mkdir(parents=True, exist_ok=True)

    output_file = (
        output_directory
        / "ghana_gdp_driver_model_dataset.csv"
    )

    complete_model_data.to_csv(
        output_file,
        index=False,
    )

    # 15. Display the results

    print("\nGDP DRIVER MODELLING DATASET")
    print(complete_model_data[
        ["year"] + value_columns
    ].to_string(index=False))

    print("\nDATASET INFORMATION")
    print("Observations:", len(complete_model_data))
    print("First year:", complete_model_data["year"].min())
    print("Last year:", complete_model_data["year"].max())
    print("Economic variables:", len(value_columns))

    print("\nMISSING VALUES")
    print(complete_model_data.isnull().sum())

    print("\nOBSERVATION STATUS COUNTS")

    for series in SERIES:
        status_column = series["column"] + "_status"

        print(
            f"{series['column']}:"
        )
        print(
            complete_model_data[status_column]
            .value_counts()
            .to_string()
        )

    print("\nSOURCES")
    for series in SERIES:
        source_column = series["column"] + "_source"
        print(
            f"{series['column']}: "
            f"{complete_model_data[source_column].unique().tolist()}"
        )

    print("\nSAVED TO:", output_file)


if __name__ == "__main__":
    prepare_gdp_driver_model_data()
