
# Ghana Macroeconomic Intelligence System
# Economic Anomaly Detection — Final Assessment

## 1. Overview

The initial economic anomaly detection phase was developed to identify historically unusual movements in three Ghanaian macroeconomic indicators:

- GDP Growth
- Inflation
- Official Exchange Rate

The objective was to establish a reusable statistical anomaly detection process that can support economic monitoring and further investigation.

This phase focused on retrospective anomaly screening rather than forecasting or real-time anomaly prediction.

## 2. Data Sources

The three indicators were obtained from the World Bank dataset stored in the project's MySQL database.

| Indicator | Observations | Coverage |
|---|---:|---|
| GDP Growth | 65 | 1961–2025 |
| Inflation | 61 | 1965–2025 |
| Official Exchange Rate | 66 | 1960–2025 |

All observations were classified as Unclassified in the database.

Consequently, detected anomalies should be treated as exploratory findings pending verification of source metadata and observation status.

## 3. Data Quality Assessment

The initial data-quality checks established:

- Total database observations examined: 72,298
- Missing values in the loaded dataset: 0
- Duplicate database records: 0
- Missing numeric values in selected indicators: 0
- Duplicate dates within selected indicators: 0
- Future-dated observations excluded: 0

All three selected indicators passed the initial structural data-readiness checks.

## 4. Data Preparation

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

## 5. Anomaly Detection Methodology

Two statistical methods were implemented.

### 5.1 Robust Z-Score

The robust Z-score measures the distance of an observation from the median using the Median Absolute Deviation (MAD).

Formula:

Robust Z-Score = 0.6745 × (Observation - Median) / MAD

An observation was flagged when:

Absolute Robust Z-Score > 3.5

### 5.2 Interquartile Range (IQR)

The IQR method identifies observations outside the following boundaries:

Lower Bound = Q1 - 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Where:

IQR = Q3 - Q1

An observation was flagged if it fell below the lower boundary or exceeded the upper boundary.

### 5.3 Combined Classification

An observation was classified as an anomaly when either method flagged it.

The implementation preserves separate flags for both methods, allowing their results to be compared.

## 6. Anomaly Detection Results

The final run produced the following results:

| Indicator | Observations | Robust Z Flags | IQR Flags | Combined Flags |
|---|---:|---:|---:|---:|
| GDP Growth | 65 | 7 | 9 | 9 |
| Inflation | 61 | 4 | 4 | 4 |
| Exchange Rate Change | 65 | 3 | 3 | 3 |
| Total | 191 | 14 | 16 | 16 |

All 16 combined anomaly flags were identified by the IQR method, while the Robust Z-Score method identified 14 of those observations.

This means that the IQR method identified two additional observations that did not exceed the Robust Z-Score threshold.

### 6.1 GDP Growth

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

### 6.2 Inflation

Four observations were flagged:

| Year | Inflation (%) |
|---|---:|
| 1977 | 116.45 |
| 1978 | 73.09 |
| 1981 | 116.50 |
| 1983 | 122.87 |

These observations represent unusually high inflation relative to the historical distribution of the selected series.

### 6.3 Exchange Rate Annual Percentage Change

Three observations were flagged:

| Year | Annual Change (%) |
|---|---:|
| 1983 | 221.09 |
| 1984 | 307.36 |
| 2000 | 104.36 |

The transformation from exchange-rate levels to annual percentage changes substantially reduced the number of flags.

This demonstrates the importance of selecting economically meaningful variables before applying statistical anomaly detection.

## 7. Interpretation and Limitations

The results provide an initial statistical screening of unusual historical economic observations.

However, several limitations apply.

### Data Classification

All observations in the selected World Bank series are classified as Unclassified.

The results should not be presented as independently verified actual economic observations until their provenance and status are confirmed.

### Historical Screening

The thresholds were calculated using the complete historical distribution of each indicator.

This is retrospective analysis. It does not establish that an observation could have been detected in real time using only information available at that date.

### Statistical Flags Are Not Economic Conclusions

An anomaly does not automatically indicate:

- An economic crisis.
- A data error.
- A policy failure.
- A structural economic break.

Each flagged observation requires economic and source-level investigation.

### Structural Changes

Historical changes in Ghana's economic structure, statistical methodology and currency arrangements may influence the distribution of the observations.

The model does not independently distinguish these structural changes from unusual economic events.

### Limited Historical Frequency

The selected indicators are annual series. They are suitable for historical macroeconomic screening but cannot provide high-frequency monitoring.

## 8. Project Files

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

## 9. Final Assessment and Decision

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

### Final Decision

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
