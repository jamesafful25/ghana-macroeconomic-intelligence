
from datetime import date

import pandas as pd

from ml.preprocessing.prepare_economic_data import (
    prepare_economic_data,
)


# 1. Define the GDP target and potential economic drivers.


SERIES = [
    {
        "source": "World Bank",
        "code": "NY.GDP.MKTP.KD.ZG",
        "column": "gdp_growth",
        "status": ["Unclassified", "Actual"],
    },
    {
        "source": "World Bank",
        "code": "FP.CPI.TOTL.ZG",
        "column": "inflation",
        "status": ["Unclassified", "Actual"],
    },
    {
        "source": "World Bank",
        "code": "PA.NUS.FCRF",
        "column": "official_exchange_rate",
        "status": ["Unclassified", "Actual"],
    },
    {
        "source": "World Bank",
        "code": "NE.EXP.GNFS.ZS",
        "column": "exports_pct_gdp",
        "status": ["Unclassified", "Actual"],
    },
    {
        "source": "World Bank",
        "code": "NE.IMP.GNFS.ZS",
        "column": "imports_pct_gdp",
        "status": ["Unclassified", "Actual"],
    },
    {
        "source": "International Monetary Fund",
        "code": "BCA_NGDPD",
        "column": "current_account_balance_pct_gdp",
        "status": ["Actual"],
    },
    {
        "source": "International Monetary Fund",
        "code": "GGXWDG_NGDP",
        "column": "government_debt_pct_gdp",
        "status": ["Actual"],
    },
    {
        "source": "International Monetary Fund",
        "code": "GGXCNL_NGDP",
        "column": "government_net_lending_pct_gdp",
        "status": ["Actual"],
    },
]



def prepare_gdp_driver_data():
    """
    Prepare an annual Ghana GDP growth dataset with
    potential economic explanatory variables.
    """

    # 2. Load and prepare the economic observations.
    # This function handles both operations internally.

    economic_data = prepare_economic_data()

    required_columns = [
        "indicator_code",
        "source_name",
        "period_start",
        "period_end",
        "value",
        "observation_status",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in economic_data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Required columns are missing: {missing_columns}"
        )

    # 3. Ensure date and numeric columns have the correct types.

    economic_data["period_start"] = pd.to_datetime(
        economic_data["period_start"],
        errors="coerce",
    )

    economic_data["period_end"] = pd.to_datetime(
        economic_data["period_end"],
        errors="coerce",
    )

    economic_data["value"] = pd.to_numeric(
        economic_data["value"],
        errors="coerce",
    )

    # 4. Remove observations with invalid dates or values.

    economic_data = economic_data.dropna(
        subset=["period_start", "period_end", "value"]
    ).copy()

    # 5. Exclude observations whose periods end in the future.

    economic_data = economic_data[
        economic_data["period_end"].dt.date <= date.today()
    ].copy()

    # 6. Extract the calendar year.

    economic_data["year"] = (
        economic_data["period_start"].dt.year
    )

    # 7. Select each required economic series.

    annual_series = []

    available_codes = set(
        economic_data["indicator_code"].astype(str)
    )

    for series in SERIES:

        source = series["source"]
        indicator_code = series["code"]
        output_column = series["column"]
        allowed_statuses = series["status"]

        selected = economic_data[
            (economic_data["source_name"] == source)
            & (
                economic_data["indicator_code"].astype(str)
                == indicator_code
            )
            & (
                economic_data["observation_status"].isin(
                    allowed_statuses
                )
            )
        ].copy()

        if selected.empty:

            print(
                f"WARNING: No eligible observations found for "
                f"{source} - {indicator_code} ({output_column})."
            )

            continue

        # 8. Check for multiple observations in the same year.

        duplicate_years = selected[
            selected.duplicated(
                subset=["year"],
                keep=False,
            )
        ]

        if not duplicate_years.empty:

            print(
                f"\nDUPLICATE ANNUAL OBSERVATIONS: "
                f"{output_column}"
            )

            print(
                duplicate_years[
                    ["year", "period_start", "period_end", "value"]
                ].to_string(index=False)
            )

            raise ValueError(
                f"{output_column} contains multiple observations "
                "for the same year. Resolve the frequency first."
            )

        # 9. Keep the year and economic value.

        selected = selected[
            ["year", "value"]
        ].copy()

        selected = selected.rename(
            columns={
                "value": output_column
            }
        )

        annual_series.append(selected)

        print(
            f"{output_column}: "
            f"{len(selected)} observations, "
            f"{selected['year'].min()}–"
            f"{selected['year'].max()}"
        )

    # 10. Report indicator codes that were not found.

    missing_codes = [
        series["code"]
        for series in SERIES
        if series["code"] not in available_codes
    ]

    if missing_codes:

        print("\nINDICATOR CODES NOT FOUND IN THE DATABASE:")

        for code in missing_codes:
            print(f"- {code}")

    # 11. Stop if no eligible economic series were found.

    if not annual_series:
        raise ValueError(
            "No eligible economic series were found."
        )

    # 12. Combine the annual series using calendar year.

    driver_data = annual_series[0]

    for annual_data in annual_series[1:]:

        driver_data = driver_data.merge(
            annual_data,
            on="year",
            how="outer",
            validate="one_to_one",
        )

    # 13. Sort the dataset chronologically.

    driver_data = driver_data.sort_values(
        "year"
    ).reset_index(drop=True)

    # 14. Display the prepared dataset.

    print("\nGHANA GDP DRIVER DATASET")

    print(
        driver_data.to_string(index=False)
    )

    print("\nDATASET INFORMATION")

    print(f"Rows: {len(driver_data)}")
    print(f"Columns: {len(driver_data.columns)}")

    print(
        f"Year range: {driver_data['year'].min()}–"
        f"{driver_data['year'].max()}"
    )

    print("\nMISSING VALUES BY COLUMN")

    print(
        driver_data.isna().sum()
    )

    print("\nDATA AVAILABILITY BY YEAR")

    print(
        driver_data.notna()
        .sum(axis=1)
        .value_counts()
        .sort_index()
        .to_string()
    )

    # 15. Save the prepared dataset.

    output_path = (
        "ml/outputs/ghana_gdp_driver_dataset.csv"
    )

    driver_data.to_csv(
        output_path,
        index=False,
    )

    print(
        f"\nDATASET SAVED TO: {output_path}"
    )

    return driver_data


if __name__ == "__main__":
    prepare_gdp_driver_data()
