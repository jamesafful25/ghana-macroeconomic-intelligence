

from pathlib import Path

import pandas as pd

from sqlalchemy.orm import Session

from app.services import economic_observation_service


# --------------------------------------------------
# STEP 1: DEFINE THE PROJECT FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

GDP_EVALUATION_FILE = (
    OUTPUT_DIR / "gdp_driver_rolling_evaluation.csv"
)

GDP_PREDICTIONS_FILE = (
    OUTPUT_DIR / "gdp_driver_rolling_predictions.csv"
)


# --------------------------------------------------
# STEP 2: DEFINE THE GDP FORECASTING SERVICE
# --------------------------------------------------

def get_gdp_forecast(db: Session):

    # Retrieve the complete GDP historical series from MySQL.

    gdp_observations = (
        economic_observation_service.get_dashboard_observations(
            db,
            indicator_code="NY.GDP.MKTP.KD.ZG",
            source_name="World Bank",
            limit=500
        )
    )


    if not gdp_observations:
        raise ValueError("No World Bank GDP observations were found.")


    # --------------------------------------------------
    # STEP 3: PREPARE THE HISTORICAL GDP OBSERVATIONS
    # --------------------------------------------------

    historical_data = []

    for observation in gdp_observations:

        historical_data.append({
            "year": observation["period_end"].year,
            "value": float(observation["value"]),
            "status": observation["observation_status"],
        })


    historical_data.sort(
        key=lambda observation: observation["year"]
    )


    # --------------------------------------------------
    # STEP 4: CALCULATE THE HISTORICAL MEAN
    # --------------------------------------------------

    gdp_values = [
        observation["value"]
        for observation in historical_data
    ]

    historical_mean = sum(gdp_values) / len(gdp_values)

    training_observations = len(gdp_values)

    training_start_year = historical_data[0]["year"]

    training_end_year = historical_data[-1]["year"]

    forecast_year = training_end_year + 1


    # --------------------------------------------------
    # STEP 5: LOAD THE EXISTING MODEL EVALUATION
    # --------------------------------------------------

    if not GDP_EVALUATION_FILE.exists():
        raise FileNotFoundError("GDP evaluation file was not found.")

    if not GDP_PREDICTIONS_FILE.exists():
        raise FileNotFoundError("GDP prediction file was not found.")


    evaluation_data = pd.read_csv(GDP_EVALUATION_FILE)

    prediction_data = pd.read_csv(GDP_PREDICTIONS_FILE)


    # Identify the Historical Mean evaluation result.

    historical_mean_result = evaluation_data[
        evaluation_data["model"] == "Historical Mean"
    ]

    if historical_mean_result.empty:
        raise ValueError("Historical Mean evaluation was not found.")

    best_model = historical_mean_result.iloc[0]


    # --------------------------------------------------
    # STEP 6: PREPARE HISTORICAL MODEL PREDICTIONS
    # --------------------------------------------------

    historical_predictions = prediction_data[
        [
            "year",
            "actual_gdp_growth",
            "historical_mean_prediction",
            "original_regression_prediction",
            "transformed_regression_prediction",
        ]
    ].to_dict(orient="records")


    # --------------------------------------------------
    # STEP 7: PREPARE THE FORECAST RESPONSE
    # --------------------------------------------------

    forecast_result = {

        "indicator": "Ghana GDP Growth",

        "forecast_year": forecast_year,

        "predicted_growth": round(
            float(historical_mean), 4
        ),

        "model": "Historical Mean",

        "model_status": "Experimental benchmark",

        "training_start_year": training_start_year,

        "training_end_year": training_end_year,

        "training_observations": training_observations,

        "source": "World Bank",

        "observation_status": "Unclassified",

        "historical_observations": historical_data,

        "evaluation_period": {
            "start_year": int(best_model["forecast_start_year"]),
            "end_year": int(best_model["forecast_end_year"]),
            "number_of_forecasts": int(best_model["number_of_forecasts"]),
        },

        "evaluation": {
            "mae": round(float(best_model["mae"]), 4),
            "rmse": round(float(best_model["rmse"]), 4),
        },

        "evaluation_training_period": {
            "start_year": 1990,
            "end_year": 2024,
            "description": "GDP driver complete-case evaluation dataset",
        },

        "historical_predictions": historical_predictions,
    }


    return forecast_result
