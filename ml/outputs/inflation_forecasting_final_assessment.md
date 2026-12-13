# Ghana Inflation Forecasting: Final Assessment

## 1. Objective

Evaluate simple forecasting methods for Ghana's annual inflation rate.

## 2. Dataset

- Source: World Bank
- Indicator: FP.CPI.TOTL.ZG
- Observations: 61
- Coverage: 1965–2025
- Observation status: Unclassified
- Missing values: 0

## 3. Models evaluated

1. Historical Mean
2. Naive Inflation
3. Linear Regression using previous-year inflation

## 4. Model evaluation

Forecast period: 2011–2025

Number of forecasts: 15

| Model | MAE | RMSE |
|---|---:|---:|
| Naive Inflation | 5.0605 | 7.7024 |
| Linear Regression | 10.0541 | 10.3258 |
| Historical Mean | 14.7841 | 15.7074 |

Naive Inflation produced the lowest MAE and RMSE.

## 5. Forecast error analysis

Naive Inflation performance:

- Overall MAE: 5.0605 percentage points.
- Maximum absolute error: 21.2848 percentage points.
- Large inflation changes: 5 observations.
- MAE during large changes: 11.4242.
- MAE during smaller changes: 1.8787.

The model performed substantially worse during large inflation changes.

The 2022 inflation acceleration was its largest forecasting miss.

## 6. Final assessment

Retain Naive Inflation as the preferred baseline.

It is a useful reference for future model comparisons, but it should not be treated as a reliable production forecasting model.

The evaluation period contains only 15 forecasts and should be interpreted cautiously.

## 7. Data limitations

- All observations are classified as Unclassified.
- The series contains annual rather than monthly inflation data.
- Major economic shocks are difficult for simple baseline models to anticipate.
- The results do not establish that previous-year inflation is a causal determinant of future inflation.

## 8. Decision

Close the current inflation baseline modelling phase.

Do not conduct further baseline experiments unless new data or a clearly justified modelling requirement becomes available.

## 9. Next development phase

Proceed to Ghana exchange-rate analysis and forecasting.
