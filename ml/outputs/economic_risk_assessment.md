
# Ghana Macroeconomic Intelligence System
# Economic Risk Indicators and Signals — Final Assessment

## 1. Overview

This component combines three macroeconomic indicators to provide a structured historical view of Ghana's economic conditions.

The indicators analysed are:

- GDP Growth
- Inflation
- Official Exchange Rate Annual Percentage Change

The objective is to classify historical economic observations into risk categories and identify unusual historical movements.

This is an initial analytical monitoring framework, not a live economic risk forecasting system.

## 2. Data Sources and Coverage

The selected observations originate from the World Bank dataset already integrated into the project.

| Indicator | Observations | Coverage |
|---|---:|---|
| GDP Growth | 65 | 1961–2025 |
| Inflation | 61 | 1965–2025 |
| Exchange Rate Annual Percentage Change | 65 | 1961–2025 |
| Total | 191 | 1961–2025 |

All 191 observations have an Unclassified observation status.

Consequently, the results must be interpreted as exploratory historical analysis rather than verified actual economic performance.

## 3. Data Preparation

The preparation module:

- Loaded the previously prepared economic observations.
- Loaded the completed anomaly detection results.
- Combined the datasets using indicator name and observation date.
- Preserved the original observation status.
- Retained the existing anomaly flags.
- Saved the combined dataset.

Output:

`ml/outputs/economic_risk_input.csv`

## 4. Risk Classification Methodology

A transparent rule-based approach was used.

No additional machine-learning model was trained.

### 4.1 GDP Growth

| Condition | Classification |
|---|---|
| GDP growth below 0% | High Risk |
| GDP growth from 0% to below 3% | Moderate Risk |
| GDP growth of 3% or higher | Low Risk |

### 4.2 Inflation

| Condition | Classification |
|---|---|
| Inflation of 20% or higher | High Risk |
| Inflation from 10% to below 20% | Moderate Risk |
| Inflation below 10% | Low Risk |

### 4.3 Exchange Rate Depreciation

The annual percentage change in the official exchange rate was used.

A positive percentage change indicates depreciation of the Ghanaian cedi against the US dollar.

A negative percentage change indicates appreciation.

| Condition | Classification |
|---|---|
| Depreciation of 20% or higher | High Risk |
| Depreciation from 10% to below 20% | Moderate Risk |
| Depreciation below 10% | Low Risk |

Negative exchange-rate changes are classified as Low Risk under this simple depreciation rule. This does not mean appreciation is always economically beneficial.

### Important Threshold Qualification

The thresholds above are provisional analytical assumptions established for this project.

They are not presented as official Bank of Ghana targets, government policy limits or internationally approved crisis thresholds.

They should be reviewed before operational deployment.

## 5. Historical Risk Classification Results

The classification process produced the following results.

| Indicator | High Risk | Moderate Risk | Low Risk |
|---|---:|---:|---:|
| GDP Growth | 8 | 9 | 48 |
| Inflation | 27 | 22 | 12 |
| Exchange Rate Depreciation | 26 | 9 | 30 |
| **Total** | **61** | **40** | **90** |

These figures represent historical observation classifications, not the number of separate economic crises.

## 6. Statistical Anomaly Warnings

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

## 7. Latest Available Observations

The latest observations in the dataset are from 2025.

| Indicator | 2025 Value | Risk Classification |
|---|---:|---|
| GDP Growth | 5.9544% | Low Risk |
| Inflation | 14.2047% | Moderate Risk |
| Exchange Rate Annual Change | -11.4591% | Low Risk |

All three observations retain an Unclassified status.

These results must not be interpreted as verified current economic conditions.

## 8. Output Files

The component produced the following files.

### Prepared Input

`ml/outputs/economic_risk_input.csv`

Contains the combined economic observations and anomaly flags.

### Risk Classification Results

`ml/outputs/economic_risk_indicators.csv`

Contains:

- Economic indicator name
- Observation date
- Economic value
- Observation status
- Risk classification
- Anomaly warning

### Python Modules

`ml/preprocessing/prepare_economic_risk_data.py`

Prepares the economic risk input dataset.

`ml/models/economic_risk_indicators.py`

Calculates the rule-based risk classifications and anomaly warnings.

## 9. Limitations

The following limitations apply:

1. All selected observations have an Unclassified source status.
2. The data is annual, so it does not capture short-term economic developments.
3. Risk thresholds are provisional analytical assumptions.
4. The classification system does not establish causation.
5. Anomaly detection is retrospective and uses the historical distribution.
6. The framework does not yet calculate an integrated national economic risk score.
7. Low Risk does not mean that an indicator has no economic vulnerabilities.
8. The framework does not yet incorporate all relevant economic indicators, fiscal conditions, monetary policy or external-sector vulnerabilities.

## 10. Final Assessment and Decision

The Economic Risk Indicators and Signals component has successfully combined GDP growth, inflation and exchange-rate movements into a reusable historical monitoring dataset.

The framework demonstrates how economic observations can be translated into transparent risk categories while retaining separate statistical anomaly warnings.

The component is suitable for exploratory historical monitoring and further development.

It is not yet suitable for issuing authoritative real-time economic risk assessments because of the Unclassified source observations, annual data frequency and provisional thresholds.

The next development stage should focus on integrating additional verified economic indicators and improving the monitoring framework rather than creating unnecessary additional forecasting models.

**Final Status: Initial Economic Risk Monitoring Framework Completed.**
