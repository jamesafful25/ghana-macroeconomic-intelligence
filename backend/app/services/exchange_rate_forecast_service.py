
from pathlib import Path

import pandas as pd

from sklearn.linear_model import LinearRegression

from sqlalchemy.orm import Session

from app.services import economic_observation_service


# --------------------------------------------------
# STEP 1: DEFINE THE PROJECT FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

EXCHANGE_RATE_EVALUATION_FILE = (
    OUTPUT_DIR / "exchange_rate_baseline_evaluation.csv"
)

EXCHANGE_RATE_PREDICTIONS_FILE = (
    OUTPUT_DIR / "exchange_rate_baseline_predictions.csv"
)


# --------------------------------------------------
# STEP 2: DEFINE THE EXCHANGE-RATE FORECASTING SERVICE
# --------------------------------------------------

def get_exchange_rate_forecast(db: Session):

    # Retrieve annual exchange-rate observations from MySQL.

    exchange_rate_observations = (
        economic_observation_service.get_dashboard_observations(
            db,
            indicator_code="PA.NUS.FCRF",
            source_name="World Bank",
            limit=500
        )
    )

    if not exchange_rate_observations:
        raise ValueError(
            "No World Bank exchange-rate observations were found."
        )


    # --------------------------------------------------
    # STEP 3: PREPARE THE HISTORICAL EXCHANGE-RATE DATA
    # --------------------------------------------------

    historical_data = []

    for observation in exchange_rate_observations:

        historical_data.append({
            "year": observation["period_end"].year,
            "value": float(observation["value"]),
            "status": observation["observation_status"]
        })

    historical_data.sort(
        key=lambda observation: observation["year"]
    )

    exchange_rate_data = pd.DataFrame(historical_data)

    exchange_rate_data = exchange_rate_data.sort_values(
        "year"
    ).reset_index(drop=True)


    # --------------------------------------------------
    # STEP 4: CALCULATE ANNUAL EXCHANGE-RATE DEPRECIATION
    # --------------------------------------------------

    exchange_rate_data["depreciation_pct"] = (
        exchange_rate_data["value"].pct_change() * 100
    )

    exchange_rate_data = exchange_rate_data.dropna(
        subset=["depreciation_pct"]
    ).reset_index(drop=True)

    if len(exchange_rate_data) < 3:
        raise ValueError(
            "Insufficient exchange-rate observations for forecasting."
        )

    exchange_rate_data["previous_depreciation"] = (
        exchange_rate_data["depreciation_pct"].shift(1)
    )


    # --------------------------------------------------
    # STEP 5: PREPARE THE REGRESSION TRAINING DATA
    # --------------------------------------------------

    regression_training_data = exchange_rate_data.dropna(
        subset=["previous_depreciation"]
    ).copy()

    X_train = regression_training_data[
        ["previous_depreciation"]
    ]

    y_train = regression_training_data[
        "depreciation_pct"
    ]

    training_observations = len(regression_training_data)

    training_start_year = int(
        regression_training_data["year"].iloc[0]
    )

    training_end_year = int(
        exchange_rate_data["year"].iloc[-1]
    )

    forecast_year = training_end_year + 1


    # --------------------------------------------------
    # STEP 6: TRAIN THE LINEAR REGRESSION MODEL
    # --------------------------------------------------

    regression_model = LinearRegression()

    regression_model.fit(
        X_train,
        y_train
    )


    # --------------------------------------------------
    # STEP 7: GENERATE THE NEXT-YEAR FORECAST
    # --------------------------------------------------

    previous_depreciation = float(
        exchange_rate_data["depreciation_pct"].iloc[-1]
    )

    X_forecast = pd.DataFrame({
        "previous_depreciation": [
            previous_depreciation
        ]
    })

    predicted_depreciation = regression_model.predict(
        X_forecast
    )[0]

    predicted_depreciation = float(
        predicted_depreciation
    )


    # Calculate the implied exchange-rate level.

    latest_exchange_rate = float(
        historical_data[-1]["value"]
    )

    predicted_exchange_rate = (
        latest_exchange_rate *
        (1 + predicted_depreciation / 100)
    )


    # --------------------------------------------------
    # STEP 8: LOAD THE EXISTING MODEL EVALUATION FILES
    # --------------------------------------------------

    if not EXCHANGE_RATE_EVALUATION_FILE.exists():
        raise FileNotFoundError(
            "Exchange-rate evaluation file was not found."
        )

    if not EXCHANGE_RATE_PREDICTIONS_FILE.exists():
        raise FileNotFoundError(
            "Exchange-rate prediction file was not found."
        )

    evaluation_data = pd.read_csv(
        EXCHANGE_RATE_EVALUATION_FILE
    )

    prediction_data = pd.read_csv(
        EXCHANGE_RATE_PREDICTIONS_FILE
    )


    # Identify the Linear Regression evaluation result.

    regression_result = evaluation_data[
        evaluation_data["model"] == "Linear Regression"
    ]

    if regression_result.empty:
        raise ValueError(
            "Linear Regression evaluation was not found."
        )

    best_model = regression_result.iloc[0]


    # --------------------------------------------------
    # STEP 9: PREPARE HISTORICAL MODEL PREDICTIONS
    # --------------------------------------------------

    historical_predictions = prediction_data[
        [
            "year",
            "actual_depreciation",
            "historical_mean_prediction",
            "naive_prediction",
            "regression_prediction",
            "training_observations"
        ]
    ].to_dict(orient="records")


    # --------------------------------------------------
    # STEP 10: PREPARE THE FORECAST RESPONSE
    # --------------------------------------------------

    forecast_result = {

        "indicator": "Ghana Official Exchange Rate",

        "forecast_year": forecast_year,

        "predicted_depreciation": round(
            predicted_depreciation, 4
        ),

        "predicted_exchange_rate": round(
            predicted_exchange_rate, 4
        ),

        "latest_exchange_rate": round(
            latest_exchange_rate, 4
        ),

        "previous_depreciation": round(
            previous_depreciation, 4
        ),

        "model": "Linear Regression",

        "model_status": "Experimental benchmark",

        "training_start_year": training_start_year,

        "training_end_year": training_end_year,

        "training_observations": training_observations,

        "source": "World Bank",

        "observation_status": "Unclassified",

        "exchange_rate_unit": "Ghana cedis per US dollar",

        "forecast_target": "Annual exchange-rate depreciation (%)",

        "historical_observations": historical_data,

        "evaluation_period": {
            "start_year": int(best_model["forecast_start_year"]),
            "end_year": int(best_model["forecast_end_year"]),
            "number_of_forecasts": int(
                best_model["number_of_forecasts"]
            )
        },

        "evaluation": {
            "mae": round(float(best_model["mae"]), 4),
            "rmse": round(float(best_model["rmse"]), 4),
            "mean_error": round(
                float(best_model["mean_error"]), 4
            )
        },

        "historical_predictions": historical_predictions
    }

    return forecast_result
