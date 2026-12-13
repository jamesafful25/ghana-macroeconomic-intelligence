
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# --------------------------------------------------
# STEP 1: DEFINE FILE PATHS AND MODEL FEATURES
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml" / "outputs"

ORIGINAL_FILE = OUTPUT_DIR / "ghana_gdp_driver_model_dataset.csv"

TRANSFORMED_FILE = OUTPUT_DIR / "ghana_gdp_driver_transformed_dataset.csv"


ORIGINAL_FEATURES = [
    "inflation",
    "official_exchange_rate",
    "current_account_balance_pct_gdp",
    "government_net_lending_pct_gdp",
]

TRANSFORMED_FEATURES = [
    "inflation",
    "exchange_rate_pct_change",
    "current_account_balance_change",
    "government_debt_change",
    "government_net_lending_change",
]

FIRST_TEST_YEAR = 2011


# --------------------------------------------------
# STEP 2: LOAD THE TWO DATASETS
# --------------------------------------------------

original_data = pd.read_csv(ORIGINAL_FILE)

transformed_data = pd.read_csv(TRANSFORMED_FILE)

original_data = original_data.sort_values("year").reset_index(drop=True)

transformed_data = transformed_data.sort_values("year").reset_index(drop=True)


# --------------------------------------------------
# STEP 3: VALIDATE THE DATASETS
# --------------------------------------------------

required_original_columns = [
    "year",
    "gdp_growth",
] + ORIGINAL_FEATURES

required_transformed_columns = [
    "year",
    "gdp_growth",
] + TRANSFORMED_FEATURES


for column in required_original_columns:
    if column not in original_data.columns:
        raise ValueError(f"Missing original dataset column: {column}")


for column in required_transformed_columns:
    if column not in transformed_data.columns:
        raise ValueError(f"Missing transformed dataset column: {column}")


if original_data[required_original_columns].isnull().any().any():
    raise ValueError("Original model dataset contains missing values.")


if transformed_data[required_transformed_columns].isnull().any().any():
    raise ValueError("Transformed model dataset contains missing values.")


# --------------------------------------------------
# STEP 4: IDENTIFY COMMON FORECAST YEARS
# --------------------------------------------------

original_years = set(original_data["year"])

transformed_years = set(transformed_data["year"])

common_years = sorted(original_years.intersection(transformed_years))

forecast_years = [
    year for year in common_years
    if year >= FIRST_TEST_YEAR
]


if not forecast_years:
    raise ValueError("No common forecast years are available.")


print("\nROLLING-ORIGIN EVALUATION")

print(f"First forecast year: {forecast_years[0]}")
print(f"Last forecast year: {forecast_years[-1]}")
print(f"Number of forecasts: {len(forecast_years)}")


# --------------------------------------------------
# STEP 5: GENERATE EXPANDING-WINDOW FORECASTS
# --------------------------------------------------

prediction_records = []


for forecast_year in forecast_years:

    # Original dataset:
    # Training data contains only years before forecast year.

    original_train = original_data[
        original_data["year"] < forecast_year
    ]

    original_test = original_data[
        original_data["year"] == forecast_year
    ]


    # Transformed dataset:
    # Training data contains only years before forecast year.

    transformed_train = transformed_data[
        transformed_data["year"] < forecast_year
    ]

    transformed_test = transformed_data[
        transformed_data["year"] == forecast_year
    ]


    # Confirm that each dataset has one forecast-year observation.

    if len(original_test) != 1 or len(transformed_test) != 1:
        raise ValueError(
            f"Expected one observation for {forecast_year}."
        )


    # Confirm that both datasets contain the same actual GDP growth.

    original_actual = float(original_test["gdp_growth"].iloc[0])

    transformed_actual = float(transformed_test["gdp_growth"].iloc[0])

    if not np.isclose(original_actual, transformed_actual):
        raise ValueError(
            f"GDP growth mismatch in forecast year {forecast_year}."
        )


    # --------------------------------------------------
    # MODEL 1: HISTORICAL MEAN
    # --------------------------------------------------

    historical_mean_prediction = original_train["gdp_growth"].mean()


    # --------------------------------------------------
    # MODEL 2: ORIGINAL REGRESSION
    # --------------------------------------------------

    original_model = LinearRegression()

    original_model.fit(
        original_train[ORIGINAL_FEATURES],
        original_train["gdp_growth"],
    )

    original_prediction = original_model.predict(
        original_test[ORIGINAL_FEATURES]
    )[0]


    # --------------------------------------------------
    # MODEL 3: TRANSFORMED REGRESSION
    # --------------------------------------------------

    transformed_model = LinearRegression()

    transformed_model.fit(
        transformed_train[TRANSFORMED_FEATURES],
        transformed_train["gdp_growth"],
    )

    transformed_prediction = transformed_model.predict(
        transformed_test[TRANSFORMED_FEATURES]
    )[0]


    # --------------------------------------------------
    # STORE THE FORECAST RESULTS
    # --------------------------------------------------

    prediction_records.append({
        "year": forecast_year,
        "actual_gdp_growth": original_actual,
        "historical_mean_prediction": historical_mean_prediction,
        "original_regression_prediction": original_prediction,
        "transformed_regression_prediction": transformed_prediction,
        "original_training_observations": len(original_train),
        "transformed_training_observations": len(transformed_train),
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
    "Original Regression": "original_regression_prediction",
    "Transformed Regression": "transformed_regression_prediction",
}


evaluation_records = []


for model_name, prediction_column in model_columns.items():

    actual_values = predictions["actual_gdp_growth"]

    predicted_values = predictions[prediction_column]

    mae = mean_absolute_error(
        actual_values,
        predicted_values,
    )

    rmse = np.sqrt(
        mean_squared_error(
            actual_values,
            predicted_values,
        )
    )


    evaluation_records.append({
        "model": model_name,
        "forecast_start_year": forecast_years[0],
        "forecast_end_year": forecast_years[-1],
        "number_of_forecasts": len(predictions),
        "mae": mae,
        "rmse": rmse,
    })


evaluation = pd.DataFrame(evaluation_records)

evaluation = evaluation.sort_values("mae").reset_index(drop=True)


# --------------------------------------------------
# STEP 8: SAVE THE RESULTS
# --------------------------------------------------

predictions_file = (
    OUTPUT_DIR / "gdp_driver_rolling_predictions.csv"
)

evaluation_file = (
    OUTPUT_DIR / "gdp_driver_rolling_evaluation.csv"
)


predictions.to_csv(
    predictions_file,
    index=False,
)

evaluation.to_csv(
    evaluation_file,
    index=False,
)


# --------------------------------------------------
# STEP 9: DISPLAY THE RESULTS
# --------------------------------------------------

print("\nROLLING-ORIGIN FORECAST PREDICTIONS")

print(
    predictions.to_string(
        index=False,
        float_format=lambda value: f"{value:.3f}",
    )
)


print("\nROLLING-ORIGIN MODEL EVALUATION")

print(
    evaluation.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}",
    )
)


print("\nOUTPUT FILES")

print(predictions_file)

print(evaluation_file)
