
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error


# --------------------------------------------------
# STEP 1: DEFINE FILE PATHS AND SETTINGS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

INPUT_FILE = OUTPUT_DIR / "gdp_growth_regime_analysis.csv"

FIRST_TEST_YEAR = 2011


# --------------------------------------------------
# STEP 2: LOAD THE REGIME DATASET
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
# STEP 3: VALIDATE REQUIRED COLUMNS
# --------------------------------------------------

required_columns = [
    "year",
    "gdp_growth",
    "gdp_growth_regime",
]

for column in required_columns:

    if column not in data.columns:

        raise ValueError(
            f"Missing required column: {column}"
        )


if data[required_columns].isnull().any().any():

    raise ValueError(
        "Missing values found in required columns."
    )


# --------------------------------------------------
# STEP 4: DEFINE THE FORECAST YEARS
# --------------------------------------------------

forecast_years = sorted(
    data.loc[
        data["year"] >= FIRST_TEST_YEAR,
        "year"
    ].unique()
)


print("\nEXPANDING-WINDOW FORECAST SETTINGS")

print(f"First forecast year: {forecast_years[0]}")

print(f"Last forecast year: {forecast_years[-1]}")

print(f"Number of forecasts: {len(forecast_years)}")


# --------------------------------------------------
# STEP 5: GENERATE FORECASTS
# --------------------------------------------------

prediction_records = []


for forecast_year in forecast_years:

    # Training data contains only observations before
    # the year we want to forecast.

    train_data = data[
        data["year"] < forecast_year
    ].copy()


    # Identify the previous year's regime.

    previous_year_data = train_data[
        train_data["year"] == forecast_year - 1
    ]


    test_data = data[
        data["year"] == forecast_year
    ]


    if len(previous_year_data) != 1 or len(test_data) != 1:

        raise ValueError(
            f"Missing or duplicate annual observation "
            f"around forecast year {forecast_year}."
        )


    previous_regime = (
        previous_year_data["gdp_growth_regime"].iloc[0]
    )

    actual_growth = float(
        test_data["gdp_growth"].iloc[0]
    )


    # --------------------------------------------------
    # MODEL 1: HISTORICAL MEAN
    # --------------------------------------------------

    historical_mean_prediction = train_data[
        "gdp_growth"
    ].mean()


    # --------------------------------------------------
    # MODEL 2: NAIVE GROWTH FORECAST
    # --------------------------------------------------

    naive_prediction = float(
        previous_year_data["gdp_growth"].iloc[0]
    )


    # --------------------------------------------------
    # MODEL 3: REGIME-PERSISTENCE FORECAST
    # --------------------------------------------------

    # Find previous observations belonging to the
    # same regime as the immediately preceding year.

    same_regime_history = train_data[
        train_data["gdp_growth_regime"] == previous_regime
    ]


    # Calculate the average GDP growth within that regime.

    regime_prediction = same_regime_history[
        "gdp_growth"
    ].mean()


    prediction_records.append({

        "year": forecast_year,

        "actual_gdp_growth": actual_growth,

        "previous_year_gdp_growth": naive_prediction,

        "previous_year_regime": previous_regime,

        "historical_mean_prediction": historical_mean_prediction,

        "naive_prediction": naive_prediction,

        "regime_persistence_prediction": regime_prediction,

        "training_observations": len(train_data),

        "regime_training_observations": len(
            same_regime_history
        ),

    })


# --------------------------------------------------
# STEP 6: CREATE THE PREDICTIONS DATAFRAME
# --------------------------------------------------

predictions = pd.DataFrame(prediction_records)


# --------------------------------------------------
# STEP 7: EVALUATE THE THREE MODELS
# --------------------------------------------------

model_columns = {

    "Historical Mean": "historical_mean_prediction",

    "Naive Growth": "naive_prediction",

    "Regime Persistence": "regime_persistence_prediction",

}


evaluation_records = []


for model_name, prediction_column in model_columns.items():

    actual_values = predictions[
        "actual_gdp_growth"
    ]

    predicted_values = predictions[
        prediction_column
    ]


    mae = mean_absolute_error(
        actual_values,
        predicted_values
    )


    rmse = np.sqrt(
        mean_squared_error(
            actual_values,
            predicted_values
        )
    )


    mean_error = np.mean(
        actual_values - predicted_values
    )


    evaluation_records.append({

        "model": model_name,

        "forecast_start_year": forecast_years[0],

        "forecast_end_year": forecast_years[-1],

        "number_of_forecasts": len(predictions),

        "mean_error": mean_error,

        "mae": mae,

        "rmse": rmse,

    })


evaluation = pd.DataFrame(
    evaluation_records
)


evaluation = evaluation.sort_values(
    "mae"
).reset_index(drop=True)


# --------------------------------------------------
# STEP 8: SAVE OUTPUT FILES
# --------------------------------------------------

predictions_file = (
    OUTPUT_DIR / "gdp_growth_regime_baseline_predictions.csv"
)

evaluation_file = (
    OUTPUT_DIR / "gdp_growth_regime_baseline_evaluation.csv"
)


predictions.to_csv(
    predictions_file,
    index=False
)


evaluation.to_csv(
    evaluation_file,
    index=False
)


# --------------------------------------------------
# STEP 9: DISPLAY RESULTS
# --------------------------------------------------

print("\nREGIME-BASED FORECAST PREDICTIONS")

print(
    predictions.to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}"
    )
)


print("\nREGIME-BASED FORECAST MODEL EVALUATION")

print(
    evaluation.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}"
    )
)


print("\nBEST MODEL")

print(
    f"{evaluation.iloc[0]['model']} "
    f"with MAE of {evaluation.iloc[0]['mae']:.4f}"
)


print("\nSAVED OUTPUT FILES")

print(predictions_file)

print(evaluation_file)
