# Ghana Exchange Rate Forecasting – Final Assessment

## 1. Objective

Evaluate baseline machine learning approaches for forecasting Ghana's annual exchange-rate depreciation against the US dollar.

## 2. Data

- Source: World Bank
- Indicator: PA.NUS.FCRF
- Description: Official exchange rate (GHS per US dollar, annual average)
- Original observations: 66
- Coverage: 1960–2025
- Usable annual depreciation observations: 65
- Forecast evaluation period: 2011–2025
- Forecast observations: 15
- Data status: Unclassified

The exchange-rate series represents annual average official exchange rates. It is not a daily or monthly market exchange-rate series.

## 3. Models Evaluated

Three baseline models were evaluated using expanding-window forecasting:

1. Historical Mean
2. Naive Depreciation
3. Linear Regression using previous-year depreciation

## 4. Forecast Performance

| Model | Mean Error | MAE | RMSE |
|---|---:|---:|---:|
| Historical Mean | 10.4680 | 16.5080 | 18.8328 |
| Naive Depreciation | 0.8826 | 15.4138 | 20.0310 |
| Linear Regression | 6.2214 | 13.8033 | 17.5842 |

Linear Regression achieved the lowest MAE and RMSE among the three models.

However, its average absolute forecast error was approximately 13.8 percentage points, indicating substantial forecasting uncertainty.

## 5. Forecast Error Analysis

The five largest absolute Linear Regression forecast errors included:

- 2025: 39.3363 percentage points
- 2014: 27.5482 percentage points
- 2022: 27.1403 percentage points
- 2016: 23.2942 percentage points
- 2013: 15.9374 percentage points

In 2025, the actual annual exchange-rate movement represented appreciation of approximately 11.46%, while the model forecast depreciation of approximately 27.88%.

This illustrates the model's difficulty in anticipating changes in the direction of currency movements.

## 6. Performance During Major Currency Movements

Major currency movements were defined as absolute annual depreciation or appreciation of at least 20%.

- Major movement observations: 6
- Other observations: 9
- MAE during major movements: 11.4608
- MAE during other movements: 15.3650

Although the model recorded a lower MAE during major movements in this evaluation, the small sample does not establish reliable performance during currency shocks.

## 7. Limitations

- Only 15 forecast observations were evaluated.
- The exchange-rate series is annual, limiting the ability to capture short-term currency volatility.
- The underlying World Bank observations are classified as Unclassified in the database.
- The model uses a limited set of historical information.
- Major policy changes, external shocks, foreign-exchange supply conditions and capital flows are not explicitly represented.
- Historical performance does not guarantee future forecasting accuracy.

## 8. Final Model Decision

Linear Regression is retained as the best-performing baseline among the three models evaluated.

It is not approved as a production-grade exchange-rate forecasting model.

The model should be treated as an experimental benchmark rather than a dependable prediction of future exchange-rate movements.

## 9. Project Decision

The exchange-rate baseline forecasting phase is complete.

No further baseline model experiments are planned for this indicator at this stage.

Future improvements should focus on richer, higher-frequency exchange-rate data, additional economic drivers, data quality and broader macroeconomic monitoring.
