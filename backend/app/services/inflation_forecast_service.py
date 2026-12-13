from pathlib import Path

import pandas as pd

from sqlalchemy.orm import Session

from app.services import economic_observation_service


# --------------------------------------------------
# STEP 1: DEFINE THE PROJECT FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

INFLATION_EVALUATION_FILE = (
    OUTPUT_DIR / "inflation_baseline_evaluation.csv"
)

INFLATION_PREDICTIONS_FILE = (
    OUTPUT_DIR / "inflation_baseline_predictions.csv"
)


# --------------------------------------------------
# STEP 2: DEFINE THE INFLATION FORECASTING SERVICE
# --------------------------------------------------

def get_inflation_forecast(db: Session):

    # Retrieve the complete World Bank inflation series.

    inflation_observations = (
        economic_observation_service.get_dashboard_observations(
            db,
            indicator_code="FP.CPI.TOTL.ZG",
            source_name="World Bank",
            limit=500
        )
    )

    if not inflation_observations:
        raise ValueError(
            "No World Bank inflation observations were found."
        )


    # --------------------------------------------------
    # STEP 3: PREPARE HISTORICAL INFLATION OBSERVATIONS
    # --------------------------------------------------

    historical_data = []

    for observation in inflation_observations:

        historical_data.append({

            "year": observation["period_end"].year,

            "value": float(observation["value"]),

            "status": observation["observation_status"],

        })


    historical_data.sort(
        key=lambda observation: observation["year"]
    )


    # --------------------------------------------------
    # STEP 4: CALCULATE THE NAIVE INFLATION FORECAST
    # --------------------------------------------------

    latest_observation = historical_data[-1]

    latest_inflation = latest_observation["value"]

    training_start_year = historical_data[0]["year"]

    training_end_year = historical_data[-1]["year"]

    forecast_year = training_end_year + 1

    training_observations = len(historical_data)


    # Naive Inflation uses the latest observed value
    # as the forecast for the next year.

    predicted_inflation = latest_inflation


    # --------------------------------------------------
    # STEP 5: LOAD THE EXISTING MODEL EVALUATION
    # --------------------------------------------------

    if not INFLATION_EVALUATION_FILE.exists():

        raise FileNotFoundError(
            "Inflation evaluation file was not found."
        )

    if not INFLATION_PREDICTIONS_FILE.exists():

        raise FileNotFoundError(
            "Inflation prediction file was not found."
        )


    evaluation_data = pd.read_csv(
        INFLATION_EVALUATION_FILE
    )

    prediction_data = pd.read_csv(
        INFLATION_PREDICTIONS_FILE
    )


    # Identify the Naive Inflation evaluation result.

    naive_result = evaluation_data[
        evaluation_data["model"] == "Naive Inflation"
    ]

    if naive_result.empty:

        raise ValueError(
            "Naive Inflation evaluation was not found."
        )

    best_model = naive_result.iloc[0]


    # --------------------------------------------------
    # STEP 6: PREPARE HISTORICAL MODEL PREDICTIONS
    # --------------------------------------------------

    historical_predictions = prediction_data[
        [
            "year",
            "actual_inflation",
            "naive_prediction",
            "historical_mean_prediction",
            "regression_prediction",
        ]
    ].to_dict(orient="records")


    # --------------------------------------------------
    # STEP 7: PREPARE THE FORECAST RESPONSE
    # --------------------------------------------------

    forecast_result = {

        "indicator": "Ghana Inflation",

        "forecast_year": forecast_year,

        "predicted_inflation": round(
            float(predicted_inflation), 4
        ),

        "model": "Naive Inflation",

        "model_status": "Experimental benchmark",

        "training_start_year": training_start_year,

        "training_end_year": training_end_year,

        "training_observations": training_observations,

        "source": "World Bank",

        "observation_status": "Unclassified",

        "historical_observations": historical_data,

        "evaluation_period": {

            "start_year": int(
                best_model["forecast_start_year"]
            ),

            "end_year": int(
                best_model["forecast_end_year"]
            ),

            "number_of_forecasts": int(
                best_model["number_of_forecasts"]
            ),

        },

        "evaluation": {

            "mae": round(
                float(best_model["mae"]), 4
            ),

            "rmse": round(
                float(best_model["rmse"]), 4
            ),

        },

        "historical_predictions": historical_predictions,

    }


    return forecast_result