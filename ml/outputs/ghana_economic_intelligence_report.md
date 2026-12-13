# Ghana Macroeconomic Intelligence System

# Consolidated Economic Intelligence Report

**Reporting date: 08 December 2026**

## 1. Executive Overview

This report presents an integrated assessment of Ghana's macroeconomic indicators using historical economic observations, experimental forecasting benchmarks, statistical anomaly detection and historical risk classification.

The report consolidates five analytical components: GDP growth forecasting, inflation forecasting, exchange-rate forecasting, anomaly detection and economic risk analysis.

The historical risk dataset contains **191 observations** across **3 indicators**.

The anomaly detection component identified **16 statistically flagged observations**.

Three experimental benchmark forecasts are presented. These estimates are based on historical statistical models and must not be interpreted as official forecasts or guaranteed economic outcomes.

**Data quality notice:** The selected World Bank observations have an Unclassified status. They should not be represented as independently verified actual economic observations.

## 2. Latest Available Economic Observations

| Indicator | Observation Date | Value | Risk Level | Status |
|---|---|---:|---|---|
| GDP Growth | 2025-12-31 | 5.9544 | Low Risk | Unclassified |
| Inflation | 2025-12-31 | 14.2047 | Moderate Risk | Unclassified |
| Official Exchange Rate Annual Percentage Change | 2025-12-31 | -11.4591 | Low Risk | Unclassified |

## 3. Experimental Economic Forecast Summary

The following estimates are supplied by the backend forecast services during this report run.

| Indicator | Forecast Year | Estimate | Model | Model Status | Training Period | Training Observations | Data Status |
|---|---:|---:|---|---|---|---:|---|
| GDP Growth | 2026 | 3.7458% | Historical Mean | Experimental benchmark | 1961–2025 | 65 | Unclassified |
| Inflation | 2026 | 14.2047% | Naive Inflation | Experimental benchmark | 1965–2025 | 61 | Unclassified |
| Exchange Rate Depreciation | 2026 | 7.9074% | Linear Regression | Experimental benchmark | 1962–2025 | 64 | Unclassified |

### Implied Exchange Rate

The exchange-rate benchmark produces an implied annual exchange-rate level of **GHS 13.5497 per US dollar** for 2026, compared with the latest available annual observation of GHS 12.5568 per US dollar.

This implied level is derived from the forecast depreciation rate. It is not an independently estimated exchange-rate forecast.

**Interpretation:** These forecasts are experimental statistical benchmarks. They do not incorporate all macroeconomic drivers, policy changes or unexpected economic shocks.

## 4. AI-Assisted Economic Commentary

AI economic commentary was not supplied for this report generation run.

**Important:** This commentary is AI-assisted interpretation of quantitative results. The supplied data, observation classifications and model outputs remain the authoritative inputs to this report.

## 5. Historical Forecast Model Evaluation

The following table summarises the preferred model from each historical expanding-window evaluation.

| Indicator | Preferred Model | Evaluation Period | Forecasts | MAE | RMSE |
|---|---|---|---:|---:|---:|
| GDP Growth | Historical Mean | 2011–2024 | 14 | 2.6481 | 3.4398 |
| Inflation | Naive Inflation | 2011–2025 | 15 | 5.0605 | 7.7024 |
| Exchange Rate | Linear Regression | 2011–2025 | 15 | 13.8033 | 17.5842 |

**Metric interpretation:** Mean Absolute Error (MAE) measures the average absolute forecast error. Root Mean Squared Error (RMSE) gives greater weight to larger forecast errors. Lower values indicate better historical forecast accuracy.

**Evaluation caveat:** GDP evaluation uses 14 forecasts from 2011–2024. Its current benchmark forecast uses the full historical GDP growth series. The evaluation sample and forecast training sample are therefore different.

The exchange-rate model performed best among the tested alternatives according to MAE and RMSE. However, its historical errors remain substantial. None of the benchmark models should be treated as production-grade forecasting systems.

## 6. Historical Economic Risk Classification

| Indicator | High Risk | Moderate Risk | Low Risk |
|---|---:|---:|---:|
| GDP Growth | 8 | 9 | 48 |
| Inflation | 27 | 22 | 12 |
| Official Exchange Rate Annual Percentage Change | 26 | 9 | 30 |

### Overall Risk Classification

| Risk Level | Observations |
|---|---:|
| High Risk | 61 |
| Moderate Risk | 40 |
| Low Risk | 90 |

The classifications represent historical observations assessed using the project's provisional analytical thresholds. They do not constitute official government or central-bank risk ratings.

## 7. Statistical Anomaly Detection

The anomaly detection process identified **16 flagged observations** across three economic indicators.

| Indicator | Flagged Observations |
|---|---:|
| GDP Growth | 9 |
| Inflation | 4 |
| Official Exchange Rate Annual Percentage Change | 3 |

### Detection Method Summary

| Detection Method | Flagged Observations |
|---|---:|
| Robust Z-score | 14 |
| Interquartile Range (IQR) | 16 |

The combined anomaly dataset contains 16 unique flagged observations. The IQR method identified 16, while the Robust Z-score method identified 14. The IQR-only count was 2.

An anomaly flag indicates a statistically unusual historical observation. It does not independently establish an economic crisis, data error or the underlying cause of an economic movement.

---

## 8. Analytical Assessment Appendices

The following appendices preserve the original component assessments used in this consolidated report. They provide additional methodology, model evaluation results and analytical limitations.

---

### Appendix A — GDP Growth Forecasting Assessment

### Ghana GDP Growth Forecasting: Final Assessment

#### 1. Objective

Evaluate whether historical GDP growth and selected macroeconomic
indicators can provide useful forecasts of Ghana's annual GDP growth.

#### 2. Models and experiments completed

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

#### 3. Main rolling evaluation results

Evaluation period: 2011–2024

Number of forecasts: 14

| Model | MAE | RMSE |
|---|---:|---:|
| Historical Mean | 2.6481 | 3.4398 |
| Transformed Regression | 2.9818 | 3.6312 |
| Original Regression | 3.2556 | 3.8923 |

The Historical Mean produced the lowest MAE and RMSE in this
rolling comparison.

#### 4. Regime forecasting results

Evaluation period: 2011–2024

| Model | MAE | RMSE |
|---|---:|---:|
| Historical Mean | 2.6481 | 3.4398 |
| Regime Persistence | 2.7897 | 3.6180 |
| Naive Growth | 2.9656 | 3.5742 |

Regime Persistence performed better than Naive Growth but did not
outperform the Historical Mean.

#### 5. Final assessment

The Historical Mean is retained as the preferred baseline forecasting
method based on the completed rolling evaluation.

The transformed regression showed some improvement over the original
regression, particularly in RMSE, but did not consistently outperform
the benchmark.

Regime information provided additional analytical insight but did not
deliver a better forecasting model.

#### 6. Data limitations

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

#### 7. Decision

Close the current GDP forecasting experimentation phase.

Retain the Historical Mean as a benchmark, not as a proven
production-grade forecasting model.

Do not conduct further GDP model experiments unless new data,
better source-status verification, or a clearly justified modelling
need becomes available.

#### 8. Next development phase

Proceed to Ghana inflation forecasting using the established
data preparation, model evaluation and forecasting framework.

---

### Appendix B — Inflation Forecasting Assessment

### Ghana Inflation Forecasting: Final Assessment

#### 1. Objective

Evaluate simple forecasting methods for Ghana's annual inflation rate.

#### 2. Dataset

- Source: World Bank
- Indicator: FP.CPI.TOTL.ZG
- Observations: 61
- Coverage: 1965–2025
- Observation status: Unclassified
- Missing values: 0

#### 3. Models evaluated

1. Historical Mean
2. Naive Inflation
3. Linear Regression using previous-year inflation

#### 4. Model evaluation

Forecast period: 2011–2025

Number of forecasts: 15

| Model | MAE | RMSE |
|---|---:|---:|
| Naive Inflation | 5.0605 | 7.7024 |
| Linear Regression | 10.0541 | 10.3258 |
| Historical Mean | 14.7841 | 15.7074 |

Naive Inflation produced the lowest MAE and RMSE.

#### 5. Forecast error analysis

Naive Inflation performance:

- Overall MAE: 5.0605 percentage points.
- Maximum absolute error: 21.2848 percentage points.
- Large inflation changes: 5 observations.
- MAE during large changes: 11.4242.
- MAE during smaller changes: 1.8787.

The model performed substantially worse during large inflation changes.

The 2022 inflation acceleration was its largest forecasting miss.

#### 6. Final assessment

Retain Naive Inflation as the preferred baseline.

It is a useful reference for future model comparisons, but it should not be treated as a reliable production forecasting model.

The evaluation period contains only 15 forecasts and should be interpreted cautiously.

#### 7. Data limitations

- All observations are classified as Unclassified.
- The series contains annual rather than monthly inflation data.
- Major economic shocks are difficult for simple baseline models to anticipate.
- The results do not establish that previous-year inflation is a causal determinant of future inflation.

#### 8. Decision

Close the current inflation baseline modelling phase.

Do not conduct further baseline experiments unless new data or a clearly justified modelling requirement becomes available.

#### 9. Next development phase

Proceed to Ghana exchange-rate analysis and forecasting.

---

### Appendix C — Exchange Rate Forecasting Assessment

### Ghana Exchange Rate Forecasting – Final Assessment

#### 1. Objective

Evaluate baseline machine learning approaches for forecasting Ghana's annual exchange-rate depreciation against the US dollar.

#### 2. Data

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

#### 3. Models Evaluated

Three baseline models were evaluated using expanding-window forecasting:

1. Historical Mean
2. Naive Depreciation
3. Linear Regression using previous-year depreciation

#### 4. Forecast Performance

| Model | Mean Error | MAE | RMSE |
|---|---:|---:|---:|
| Historical Mean | 10.4680 | 16.5080 | 18.8328 |
| Naive Depreciation | 0.8826 | 15.4138 | 20.0310 |
| Linear Regression | 6.2214 | 13.8033 | 17.5842 |

Linear Regression achieved the lowest MAE and RMSE among the three models.

However, its average absolute forecast error was approximately 13.8 percentage points, indicating substantial forecasting uncertainty.

#### 5. Forecast Error Analysis

The five largest absolute Linear Regression forecast errors included:

- 2025: 39.3363 percentage points
- 2014: 27.5482 percentage points
- 2022: 27.1403 percentage points
- 2016: 23.2942 percentage points
- 2013: 15.9374 percentage points

In 2025, the actual annual exchange-rate movement represented appreciation of approximately 11.46%, while the model forecast depreciation of approximately 27.88%.

This illustrates the model's difficulty in anticipating changes in the direction of currency movements.

#### 6. Performance During Major Currency Movements

Major currency movements were defined as absolute annual depreciation or appreciation of at least 20%.

- Major movement observations: 6
- Other observations: 9
- MAE during major movements: 11.4608
- MAE during other movements: 15.3650

Although the model recorded a lower MAE during major movements in this evaluation, the small sample does not establish reliable performance during currency shocks.

#### 7. Limitations

- Only 15 forecast observations were evaluated.
- The exchange-rate series is annual, limiting the ability to capture short-term currency volatility.
- The underlying World Bank observations are classified as Unclassified in the database.
- The model uses a limited set of historical information.
- Major policy changes, external shocks, foreign-exchange supply conditions and capital flows are not explicitly represented.
- Historical performance does not guarantee future forecasting accuracy.

#### 8. Final Model Decision

Linear Regression is retained as the best-performing baseline among the three models evaluated.

It is not approved as a production-grade exchange-rate forecasting model.

The model should be treated as an experimental benchmark rather than a dependable prediction of future exchange-rate movements.

#### 9. Project Decision

The exchange-rate baseline forecasting phase is complete.

No further baseline model experiments are planned for this indicator at this stage.

Future improvements should focus on richer, higher-frequency exchange-rate data, additional economic drivers, data quality and broader macroeconomic monitoring.


---

### Appendix D — Economic Anomaly Detection Assessment


### Ghana Macroeconomic Intelligence System
### Economic Anomaly Detection — Final Assessment

#### 1. Overview

The initial economic anomaly detection phase was developed to identify historically unusual movements in three Ghanaian macroeconomic indicators:

- GDP Growth
- Inflation
- Official Exchange Rate

The objective was to establish a reusable statistical anomaly detection process that can support economic monitoring and further investigation.

This phase focused on retrospective anomaly screening rather than forecasting or real-time anomaly prediction.

#### 2. Data Sources

The three indicators were obtained from the World Bank dataset stored in the project's MySQL database.

| Indicator | Observations | Coverage |
|---|---:|---|
| GDP Growth | 65 | 1961–2025 |
| Inflation | 61 | 1965–2025 |
| Official Exchange Rate | 66 | 1960–2025 |

All observations were classified as Unclassified in the database.

Consequently, detected anomalies should be treated as exploratory findings pending verification of source metadata and observation status.

#### 3. Data Quality Assessment

The initial data-quality checks established:

- Total database observations examined: 72,298
- Missing values in the loaded dataset: 0
- Duplicate database records: 0
- Missing numeric values in selected indicators: 0
- Duplicate dates within selected indicators: 0
- Future-dated observations excluded: 0

All three selected indicators passed the initial structural data-readiness checks.

#### 4. Data Preparation

GDP Growth and Inflation were retained in their original percentage-rate form.

The Official Exchange Rate was transformed from its historical level into annual percentage change.

The calculation was:

Annual Exchange Rate Change (%) =

((Current Year Exchange Rate - Previous Year Exchange Rate)
 / Previous Year Exchange Rate) × 100

This transformation was necessary because the historical exchange-rate level changes substantially over time and is affected by Ghana's currency redenomination.

The prepared dataset contained 191 observations:

- GDP Growth: 65
- Inflation: 61
- Exchange Rate Annual Percentage Change: 65

#### 5. Anomaly Detection Methodology

Two statistical methods were implemented.

##### 5.1 Robust Z-Score

The robust Z-score measures the distance of an observation from the median using the Median Absolute Deviation (MAD).

Formula:

Robust Z-Score = 0.6745 × (Observation - Median) / MAD

An observation was flagged when:

Absolute Robust Z-Score > 3.5

##### 5.2 Interquartile Range (IQR)

The IQR method identifies observations outside the following boundaries:

Lower Bound = Q1 - 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Where:

IQR = Q3 - Q1

An observation was flagged if it fell below the lower boundary or exceeded the upper boundary.

##### 5.3 Combined Classification

An observation was classified as an anomaly when either method flagged it.

The implementation preserves separate flags for both methods, allowing their results to be compared.

#### 6. Anomaly Detection Results

The final run produced the following results:

| Indicator | Observations | Robust Z Flags | IQR Flags | Combined Flags |
|---|---:|---:|---:|---:|
| GDP Growth | 65 | 7 | 9 | 9 |
| Inflation | 61 | 4 | 4 | 4 |
| Exchange Rate Change | 65 | 3 | 3 | 3 |
| Total | 191 | 14 | 16 | 16 |

All 16 combined anomaly flags were identified by the IQR method, while the Robust Z-Score method identified 14 of those observations.

This means that the IQR method identified two additional observations that did not exceed the Robust Z-Score threshold.

##### 6.1 GDP Growth

Nine observations were flagged:

| Year | GDP Growth (%) |
|---|---:|
| 1966 | -4.26 |
| 1972 | -2.49 |
| 1975 | -12.43 |
| 1976 | -3.53 |
| 1979 | -2.51 |
| 1981 | -3.50 |
| 1982 | -6.92 |
| 1983 | -4.56 |
| 2011 | 14.05 |

The results identify unusual historical growth outcomes, including exceptionally weak growth and unusually strong growth.

##### 6.2 Inflation

Four observations were flagged:

| Year | Inflation (%) |
|---|---:|
| 1977 | 116.45 |
| 1978 | 73.09 |
| 1981 | 116.50 |
| 1983 | 122.87 |

These observations represent unusually high inflation relative to the historical distribution of the selected series.

##### 6.3 Exchange Rate Annual Percentage Change

Three observations were flagged:

| Year | Annual Change (%) |
|---|---:|
| 1983 | 221.09 |
| 1984 | 307.36 |
| 2000 | 104.36 |

The transformation from exchange-rate levels to annual percentage changes substantially reduced the number of flags.

This demonstrates the importance of selecting economically meaningful variables before applying statistical anomaly detection.

#### 7. Interpretation and Limitations

The results provide an initial statistical screening of unusual historical economic observations.

However, several limitations apply.

##### Data Classification

All observations in the selected World Bank series are classified as Unclassified.

The results should not be presented as independently verified actual economic observations until their provenance and status are confirmed.

##### Historical Screening

The thresholds were calculated using the complete historical distribution of each indicator.

This is retrospective analysis. It does not establish that an observation could have been detected in real time using only information available at that date.

##### Statistical Flags Are Not Economic Conclusions

An anomaly does not automatically indicate:

- An economic crisis.
- A data error.
- A policy failure.
- A structural economic break.

Each flagged observation requires economic and source-level investigation.

##### Structural Changes

Historical changes in Ghana's economic structure, statistical methodology and currency arrangements may influence the distribution of the observations.

The model does not independently distinguish these structural changes from unusual economic events.

##### Limited Historical Frequency

The selected indicators are annual series. They are suitable for historical macroeconomic screening but cannot provide high-frequency monitoring.

#### 8. Project Files

The anomaly detection implementation uses the following reusable modules:

| File | Responsibility |
|---|---|
| ml/exploration/anomaly_data_readiness.py | Initial data readiness checks |
| ml/preprocessing/prepare_anomaly_detection_data.py | Indicator selection and exchange-rate transformation |
| ml/models/economic_anomaly_detection.py | Reusable anomaly detection process |

Generated outputs:

| Output | Purpose |
|---|---|
| anomaly_detection_input.csv | Initial selected observations |
| anomaly_detection_prepared_data.csv | Prepared indicators |
| economic_anomaly_detection_results.csv | Complete anomaly results |
| economic_anomalies_flagged.csv | Flagged observations |

#### 9. Final Assessment and Decision

The initial anomaly detection implementation is operational.

It successfully:

1. Loads economic observations.
2. Selects the three Ghanaian macroeconomic indicators.
3. Performs initial data-readiness checks.
4. Transforms the exchange-rate level into annual percentage change.
5. Calculates robust Z-scores.
6. Applies IQR boundaries.
7. Combines the detection results.
8. Preserves source and observation-status information.
9. Saves complete results and flagged observations.

The initial phase has identified 16 statistically unusual observations across the three indicators.

##### Final Decision

The initial anomaly detection phase is considered complete as an exploratory statistical implementation.

No additional anomaly algorithms will be introduced at this stage.

Future improvements should focus on:

- Verification of observation status and source metadata.
- Economic investigation of flagged observations.
- Incorporation of additional Ghanaian economic indicators.
- Higher-frequency monitoring where reliable data is available.
- Time-aware anomaly detection for future operational monitoring.

The anomaly detection module can subsequently be integrated into the wider Ghana Macroeconomic Intelligence and Monitoring System.

---

**Project:** Ghana Macroeconomic Intelligence and Monitoring System

**Component:** Economic Anomaly Detection

**Status:** Initial implementation completed — exploratory use only

---

### Appendix E — Economic Risk Indicators Assessment


### Ghana Macroeconomic Intelligence System
### Economic Risk Indicators and Signals — Final Assessment

#### 1. Overview

This component combines three macroeconomic indicators to provide a structured historical view of Ghana's economic conditions.

The indicators analysed are:

- GDP Growth
- Inflation
- Official Exchange Rate Annual Percentage Change

The objective is to classify historical economic observations into risk categories and identify unusual historical movements.

This is an initial analytical monitoring framework, not a live economic risk forecasting system.

#### 2. Data Sources and Coverage

The selected observations originate from the World Bank dataset already integrated into the project.

| Indicator | Observations | Coverage |
|---|---:|---|
| GDP Growth | 65 | 1961–2025 |
| Inflation | 61 | 1965–2025 |
| Exchange Rate Annual Percentage Change | 65 | 1961–2025 |
| Total | 191 | 1961–2025 |

All 191 observations have an Unclassified observation status.

Consequently, the results must be interpreted as exploratory historical analysis rather than verified actual economic performance.

#### 3. Data Preparation

The preparation module:

- Loaded the previously prepared economic observations.
- Loaded the completed anomaly detection results.
- Combined the datasets using indicator name and observation date.
- Preserved the original observation status.
- Retained the existing anomaly flags.
- Saved the combined dataset.

Output:

`ml/outputs/economic_risk_input.csv`

#### 4. Risk Classification Methodology

A transparent rule-based approach was used.

No additional machine-learning model was trained.

##### 4.1 GDP Growth

| Condition | Classification |
|---|---|
| GDP growth below 0% | High Risk |
| GDP growth from 0% to below 3% | Moderate Risk |
| GDP growth of 3% or higher | Low Risk |

##### 4.2 Inflation

| Condition | Classification |
|---|---|
| Inflation of 20% or higher | High Risk |
| Inflation from 10% to below 20% | Moderate Risk |
| Inflation below 10% | Low Risk |

##### 4.3 Exchange Rate Depreciation

The annual percentage change in the official exchange rate was used.

A positive percentage change indicates depreciation of the Ghanaian cedi against the US dollar.

A negative percentage change indicates appreciation.

| Condition | Classification |
|---|---|
| Depreciation of 20% or higher | High Risk |
| Depreciation from 10% to below 20% | Moderate Risk |
| Depreciation below 10% | Low Risk |

Negative exchange-rate changes are classified as Low Risk under this simple depreciation rule. This does not mean appreciation is always economically beneficial.

##### Important Threshold Qualification

The thresholds above are provisional analytical assumptions established for this project.

They are not presented as official Bank of Ghana targets, government policy limits or internationally approved crisis thresholds.

They should be reviewed before operational deployment.

#### 5. Historical Risk Classification Results

The classification process produced the following results.

| Indicator | High Risk | Moderate Risk | Low Risk |
|---|---:|---:|---:|
| GDP Growth | 8 | 9 | 48 |
| Inflation | 27 | 22 | 12 |
| Exchange Rate Depreciation | 26 | 9 | 30 |
| **Total** | **61** | **40** | **90** |

These figures represent historical observation classifications, not the number of separate economic crises.

#### 6. Statistical Anomaly Warnings

The previous anomaly detection component was integrated into the risk dataset.

| Indicator | Anomaly Flags |
|---|---:|
| GDP Growth | 9 |
| Inflation | 4 |
| Exchange Rate Depreciation | 3 |
| **Total** | **16** |

An anomaly warning identifies an observation that is statistically unusual relative to the historical distribution.

It does not automatically establish that the observation represents an economic crisis.

Risk classifications and anomaly warnings are therefore maintained as separate outputs.

#### 7. Latest Available Observations

The latest observations in the dataset are from 2025.

| Indicator | 2025 Value | Risk Classification |
|---|---:|---|
| GDP Growth | 5.9544% | Low Risk |
| Inflation | 14.2047% | Moderate Risk |
| Exchange Rate Annual Change | -11.4591% | Low Risk |

All three observations retain an Unclassified status.

These results must not be interpreted as verified current economic conditions.

#### 8. Output Files

The component produced the following files.

##### Prepared Input

`ml/outputs/economic_risk_input.csv`

Contains the combined economic observations and anomaly flags.

##### Risk Classification Results

`ml/outputs/economic_risk_indicators.csv`

Contains:

- Economic indicator name
- Observation date
- Economic value
- Observation status
- Risk classification
- Anomaly warning

##### Python Modules

`ml/preprocessing/prepare_economic_risk_data.py`

Prepares the economic risk input dataset.

`ml/models/economic_risk_indicators.py`

Calculates the rule-based risk classifications and anomaly warnings.

#### 9. Limitations

The following limitations apply:

1. All selected observations have an Unclassified source status.
2. The data is annual, so it does not capture short-term economic developments.
3. Risk thresholds are provisional analytical assumptions.
4. The classification system does not establish causation.
5. Anomaly detection is retrospective and uses the historical distribution.
6. The framework does not yet calculate an integrated national economic risk score.
7. Low Risk does not mean that an indicator has no economic vulnerabilities.
8. The framework does not yet incorporate all relevant economic indicators, fiscal conditions, monetary policy or external-sector vulnerabilities.

#### 10. Final Assessment and Decision

The Economic Risk Indicators and Signals component has successfully combined GDP growth, inflation and exchange-rate movements into a reusable historical monitoring dataset.

The framework demonstrates how economic observations can be translated into transparent risk categories while retaining separate statistical anomaly warnings.

The component is suitable for exploratory historical monitoring and further development.

It is not yet suitable for issuing authoritative real-time economic risk assessments because of the Unclassified source observations, annual data frequency and provisional thresholds.

The next development stage should focus on integrating additional verified economic indicators and improving the monitoring framework rather than creating unnecessary additional forecasting models.

**Final Status: Initial Economic Risk Monitoring Framework Completed.**

---

## 9. Consolidated Limitations

The following limitations apply to the findings presented in this report:

1. The selected World Bank observations have an Unclassified status and have not been represented as independently verified actual data.
2. The selected macroeconomic indicators are annual and may not capture short-term developments.
3. Forecast estimates are experimental statistical benchmarks rather than official economic projections.
4. Historical forecast evaluation results do not guarantee future forecast accuracy.
5. GDP evaluation and its current forecast use different training and evaluation samples.
6. Risk classification thresholds are provisional analytical assumptions, not official policy targets.
7. Statistical anomaly detection identifies unusual observations but does not establish their causes.
8. The report does not represent a complete assessment of every Ghanaian economic vulnerability.
9. The latest available observation is not necessarily the latest verified economic data.
10. Forecast results should be refreshed when the underlying observations or forecast services are updated.

---

## 10. Overall Conclusion

The Ghana Macroeconomic Intelligence System has integrated historical economic data, experimental forecasting benchmarks, anomaly detection, historical risk classification and AI-assisted commentary into a consolidated analytical reporting process.

The platform provides a foundation for monitoring GDP growth, inflation and exchange-rate movements, identifying unusual historical observations and summarising economic risk classifications.

Further development should prioritise data verification, more frequent economic observations, broader economic drivers, forecast monitoring and automated report generation.

**Report Status: Consolidated Economic Intelligence Report Generated.**
