# Ghana GDP Growth Forecasting: Final Assessment

## 1. Objective

Evaluate whether historical GDP growth and selected macroeconomic
indicators can provide useful forecasts of Ghana's annual GDP growth.

## 2. Models and experiments completed

1. Historical Mean benchmark
2. Naive Growth benchmark
3. Linear Regression using GDP growth lags
4. Random Forest
5. Original GDP Driver Regression
6. Transformed GDP Driver Regression
7. Expanding-window rolling evaluation
8. Forecast error analysis
9. GDP growth regime analysis and transition analysis
10. Regime Persistence forecasting

## 3. Main rolling evaluation results

Evaluation period: 2011–2024

Number of forecasts: 14

| Model | MAE | RMSE |
|---|---:|---:|
| Historical Mean | 2.6481 | 3.4398 |
| Transformed Regression | 2.9818 | 3.6312 |
| Original Regression | 3.2556 | 3.8923 |

The Historical Mean produced the lowest MAE and RMSE in this
rolling comparison.

## 4. Regime forecasting results

Evaluation period: 2011–2024

| Model | MAE | RMSE |
|---|---:|---:|
| Historical Mean | 2.6481 | 3.4398 |
| Regime Persistence | 2.7897 | 3.6180 |
| Naive Growth | 2.9656 | 3.5742 |

Regime Persistence performed better than Naive Growth but did not
outperform the Historical Mean.

## 5. Final assessment

The Historical Mean is retained as the preferred baseline forecasting
method based on the completed rolling evaluation.

The transformed regression showed some improvement over the original
regression, particularly in RMSE, but did not consistently outperform
the benchmark.

Regime information provided additional analytical insight but did not
deliver a better forecasting model.

## 6. Data limitations

- The GDP growth series contains 65 annual observations from 1961
  to 2025.
- The World Bank GDP growth observations are classified as
  Unclassified in the source data.
- The rolling evaluation contains only 14 forecast observations.
- The GDP driver model has a limited complete-case sample.
- Economic relationships identified through correlations and
  regression must not be interpreted as causal effects.
- Structural breaks and exceptional economic shocks can reduce
  forecasting accuracy.

## 7. Decision

Close the current GDP forecasting experimentation phase.

Retain the Historical Mean as a benchmark, not as a proven
production-grade forecasting model.

Do not conduct further GDP model experiments unless new data,
better source-status verification, or a clearly justified modelling
need becomes available.

## 8. Next development phase

Proceed to Ghana inflation forecasting using the established
data preparation, model evaluation and forecasting framework.
