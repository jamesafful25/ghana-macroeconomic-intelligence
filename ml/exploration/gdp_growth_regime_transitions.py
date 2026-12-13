
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# STEP 1: DEFINE FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

INPUT_FILE = OUTPUT_DIR / "gdp_growth_regime_analysis.csv"

TRANSITION_MATRIX_FILE = (
    OUTPUT_DIR / "gdp_growth_regime_transition_matrix.csv"
)

TRANSITION_COUNTS_FILE = (
    OUTPUT_DIR / "gdp_growth_regime_transition_counts.csv"
)

TRANSITION_DETAILS_FILE = (
    OUTPUT_DIR / "gdp_growth_regime_transition_details.csv"
)


# --------------------------------------------------
# STEP 2: DEFINE THE REGIME ORDER
# --------------------------------------------------

REGIMES = [
    "Contraction",
    "Low Growth",
    "Moderate Growth",
    "High Growth",
]


# --------------------------------------------------
# STEP 3: LOAD THE REGIME DATASET
# --------------------------------------------------

data = pd.read_csv(INPUT_FILE)

data = data.sort_values("year").reset_index(drop=True)

print("\nLOADED GDP GROWTH REGIME DATA")

print(f"Number of observations: {len(data)}")

print(
    f"Year coverage: "
    f"{data['year'].min()} - {data['year'].max()}"
)


# --------------------------------------------------
# STEP 4: VALIDATE REQUIRED COLUMNS
# --------------------------------------------------

required_columns = [
    "year",
    "gdp_growth",
    "gdp_growth_regime",
]

for column in required_columns:

    if column not in data.columns:

        raise ValueError(
            f"Required column is missing: {column}"
        )


if data[required_columns].isnull().any().any():

    raise ValueError(
        "Missing values found in regime dataset."
    )


# --------------------------------------------------
# STEP 5: CREATE PREVIOUS-YEAR REGIME
# --------------------------------------------------

data["previous_year"] = data["year"].shift(1)

data["previous_regime"] = (
    data["gdp_growth_regime"].shift(1)
)


# --------------------------------------------------
# STEP 6: IDENTIFY REGIME TRANSITIONS
# --------------------------------------------------

data["regime_changed"] = (
    data["gdp_growth_regime"]
    != data["previous_regime"]
)

transitions = data.dropna(
    subset=["previous_regime"]
).copy()


transitions["previous_year"] = (
    transitions["previous_year"].astype(int)
)


# --------------------------------------------------
# STEP 7: CHECK FOR MISSING YEARS
# --------------------------------------------------

transitions["consecutive_years"] = (
    transitions["year"] - transitions["previous_year"]
)


if (transitions["consecutive_years"] != 1).any():

    raise ValueError(
        "Non-consecutive years found. "
        "Check the dataset before calculating transitions."
    )


# --------------------------------------------------
# STEP 8: CALCULATE TRANSITION COUNTS
# --------------------------------------------------

transition_counts = pd.crosstab(
    transitions["previous_regime"],
    transitions["gdp_growth_regime"],
)

transition_counts = transition_counts.reindex(
    index=REGIMES,
    columns=REGIMES,
    fill_value=0,
)


# --------------------------------------------------
# STEP 9: CALCULATE TRANSITION PROBABILITIES
# --------------------------------------------------

transition_probabilities = transition_counts.div(
    transition_counts.sum(axis=1).replace(0, pd.NA),
    axis=0,
)

transition_probabilities = transition_probabilities.fillna(0)


# --------------------------------------------------
# STEP 10: CALCULATE REGIME PERSISTENCE
# --------------------------------------------------

persistence_records = []

for regime in REGIMES:

    number_of_transitions = int(
        transition_counts.loc[regime].sum()
    )

    same_regime_transitions = int(
        transition_counts.loc[regime, regime]
    )

    if number_of_transitions > 0:

        persistence_rate = (
            same_regime_transitions
            / number_of_transitions
            * 100
        )

    else:

        persistence_rate = 0


    persistence_records.append({
        "regime": regime,
        "number_of_transitions": number_of_transitions,
        "same_regime_transitions": same_regime_transitions,
        "persistence_rate_pct": persistence_rate,
    })


persistence_summary = pd.DataFrame(
    persistence_records
)


# --------------------------------------------------
# STEP 11: CREATE YEAR-BY-YEAR TRANSITION DETAILS
# --------------------------------------------------

transition_details = transitions[
    [
        "previous_year",
        "year",
        "previous_regime",
        "gdp_growth_regime",
        "gdp_growth",
        "regime_changed",
    ]
].copy()


# --------------------------------------------------
# STEP 12: CALCULATE OVERALL REGIME PERSISTENCE
# --------------------------------------------------

total_transitions = len(transitions)

same_regime_transitions = int(
    transitions["regime_changed"].eq(False).sum()
)

overall_persistence = (
    same_regime_transitions
    / total_transitions
    * 100
)


# --------------------------------------------------
# STEP 13: SAVE OUTPUT FILES
# --------------------------------------------------

transition_counts.to_csv(
    TRANSITION_COUNTS_FILE
)

transition_probabilities.to_csv(
    TRANSITION_MATRIX_FILE
)

transition_details.to_csv(
    TRANSITION_DETAILS_FILE,
    index=False,
)


# --------------------------------------------------
# STEP 14: DISPLAY RESULTS
# --------------------------------------------------

print("\nREGIME TRANSITION COUNTS")

print(transition_counts.to_string())


print("\nREGIME TRANSITION PROBABILITIES (%)")

print(
    (transition_probabilities * 100).round(2).to_string()
)


print("\nREGIME PERSISTENCE SUMMARY")

print(
    persistence_summary.to_string(
        index=False,
        float_format=lambda value: f"{value:.2f}",
    )
)


print("\nYEAR-BY-YEAR REGIME TRANSITIONS")

print(transition_details.to_string(index=False))


print("\nOVERALL REGIME PERSISTENCE")

print(
    f"Same regime in consecutive years: "
    f"{same_regime_transitions}/{total_transitions}"
)

print(
    f"Overall persistence rate: "
    f"{overall_persistence:.2f}%"
)


print("\nSAVED OUTPUT FILES")

print(TRANSITION_COUNTS_FILE)

print(TRANSITION_MATRIX_FILE)

print(TRANSITION_DETAILS_FILE)
