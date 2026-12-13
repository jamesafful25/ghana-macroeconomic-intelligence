
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# STEP 1: DEFINE FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

INPUT_FILE = OUTPUT_DIR / "ghana_gdp_driver_model_dataset.csv"

OUTPUT_FILE = OUTPUT_DIR / "gdp_growth_regime_analysis.csv"

SUMMARY_FILE = OUTPUT_DIR / "gdp_growth_regime_summary.csv"


# --------------------------------------------------
# STEP 2: LOAD THE GDP DRIVER DATASET
# --------------------------------------------------

data = pd.read_csv(INPUT_FILE)

data = data.sort_values("year").reset_index(drop=True)

print("\nLOADED GDP DRIVER DATA")

print(f"Number of observations: {len(data)}")

print(
    f"Year coverage: "
    f"{data['year'].min()} - {data['year'].max()}"
)


# --------------------------------------------------
# STEP 3: VALIDATE REQUIRED VARIABLES
# --------------------------------------------------

required_columns = [
    "year",
    "gdp_growth",
    "inflation",
    "official_exchange_rate",
    "current_account_balance_pct_gdp",
    "government_debt_pct_gdp",
    "government_net_lending_pct_gdp",
]

for column in required_columns:

    if column not in data.columns:

        raise ValueError(
            f"Required column is missing: {column}"
        )


if data[required_columns].isnull().any().any():

    raise ValueError(
        "Missing values found in the required analysis variables."
    )


# --------------------------------------------------
# STEP 4: CLASSIFY GDP GROWTH REGIMES
# --------------------------------------------------

def classify_gdp_regime(gdp_growth):

    if gdp_growth < 0:

        return "Contraction"

    elif gdp_growth < 3:

        return "Low Growth"

    elif gdp_growth < 6:

        return "Moderate Growth"

    else:

        return "High Growth"


data["gdp_growth_regime"] = data["gdp_growth"].apply(
    classify_gdp_regime
)


# --------------------------------------------------
# STEP 5: CALCULATE EXCHANGE RATE DEPRECIATION
# --------------------------------------------------

data["previous_year_exchange_rate"] = (
    data["official_exchange_rate"].shift(1)
)

data["exchange_rate_depreciation_pct"] = (
    (
        data["official_exchange_rate"]
        - data["previous_year_exchange_rate"]
    )
    / data["previous_year_exchange_rate"]
) * 100


# --------------------------------------------------
# STEP 6: DEFINE THE ECONOMIC VARIABLES
# --------------------------------------------------

economic_variables = [
    "gdp_growth",
    "inflation",
    "exchange_rate_depreciation_pct",
    "current_account_balance_pct_gdp",
    "government_debt_pct_gdp",
    "government_net_lending_pct_gdp",
]


# --------------------------------------------------
# STEP 7: CALCULATE REGIME-LEVEL STATISTICS
# --------------------------------------------------

regime_summary = (
    data.groupby("gdp_growth_regime")
    .agg(
        number_of_years=("year", "count"),
        first_year=("year", "min"),
        last_year=("year", "max"),
        average_gdp_growth=("gdp_growth", "mean"),
        average_inflation=("inflation", "mean"),
        average_exchange_rate_depreciation=(
            "exchange_rate_depreciation_pct",
            "mean",
        ),
        average_current_account_balance=(
            "current_account_balance_pct_gdp",
            "mean",
        ),
        average_government_debt=(
            "government_debt_pct_gdp",
            "mean",
        ),
        average_government_net_lending=(
            "government_net_lending_pct_gdp",
            "mean",
        ),
    )
    .reset_index()
)


# --------------------------------------------------
# STEP 8: CALCULATE REGIME FREQUENCIES
# --------------------------------------------------

regime_summary["percentage_of_years"] = (
    regime_summary["number_of_years"]
    / len(data)
    * 100
)


# --------------------------------------------------
# STEP 9: SAVE THE ANALYSIS
# --------------------------------------------------

data.to_csv(
    OUTPUT_FILE,
    index=False,
)

regime_summary.to_csv(
    SUMMARY_FILE,
    index=False,
)


# --------------------------------------------------
# STEP 10: DISPLAY RESULTS
# --------------------------------------------------

print("\nGDP GROWTH REGIME CLASSIFICATION")

print(
    data[
        [
            "year",
            "gdp_growth",
            "gdp_growth_regime",
            "inflation",
            "exchange_rate_depreciation_pct",
        ]
    ].to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}",
    )
)


print("\nGDP GROWTH REGIME SUMMARY")

print(
    regime_summary.to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}",
    )
)


print("\nSAVED OUTPUT FILES")

print(OUTPUT_FILE)

print(SUMMARY_FILE)
