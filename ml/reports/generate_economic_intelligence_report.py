
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd


# ============================================================
# STEP 1: DEFINE PROJECT FILE PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_FOLDER = PROJECT_ROOT / "ml" / "outputs"

RISK_DATA_FILE = OUTPUT_FOLDER / "economic_risk_indicators.csv"
ANOMALY_DATA_FILE = OUTPUT_FOLDER / "economic_anomalies_flagged.csv"

GDP_EVALUATION_FILE = OUTPUT_FOLDER / "gdp_driver_rolling_evaluation.csv"
INFLATION_EVALUATION_FILE = OUTPUT_FOLDER / "inflation_baseline_evaluation.csv"
EXCHANGE_EVALUATION_FILE = OUTPUT_FOLDER / "exchange_rate_forecast_error_summary.csv"

REPORT_FILE = OUTPUT_FOLDER / "ghana_economic_intelligence_report.md"


# ============================================================
# STEP 2: DEFINE THE FIVE ASSESSMENT DOCUMENTS
# ============================================================

ASSESSMENT_FILES = [
    {
        "title": "GDP Growth Forecasting Assessment",
        "file": OUTPUT_FOLDER / "gdp_forecasting_final_assessment.md",
    },
    {
        "title": "Inflation Forecasting Assessment",
        "file": OUTPUT_FOLDER / "inflation_forecasting_final_assessment.md",
    },
    {
        "title": "Exchange Rate Forecasting Assessment",
        "file": OUTPUT_FOLDER / "exchange_rate_forecasting_final_assessment.md",
    },
    {
        "title": "Economic Anomaly Detection Assessment",
        "file": OUTPUT_FOLDER / "anomaly_detection_final_assessment.md",
    },
    {
        "title": "Economic Risk Indicators Assessment",
        "file": OUTPUT_FOLDER / "economic_risk_assessment.md",
    },
]


# ============================================================
# STEP 3: PREPARE THE CURRENT FORECAST SNAPSHOT
# ============================================================

def build_forecast_snapshot(forecasts):

    gdp = forecasts["gdp"]
    inflation = forecasts["inflation"]
    exchange_rate = forecasts["exchange_rate"]

    forecast_snapshot = [
        {
            "indicator": "GDP Growth",
            "year": gdp["forecast_year"],
            "forecast": gdp["predicted_growth"],
            "unit": "%",
            "model": gdp["model"],
            "model_status": gdp["model_status"],
            "training_period": (
                f"{gdp['training_start_year']}–"
                f"{gdp['training_end_year']}"
            ),
            "training_observations": gdp["training_observations"],
            "observation_status": gdp["observation_status"],
        },
        {
            "indicator": "Inflation",
            "year": inflation["forecast_year"],
            "forecast": inflation["predicted_inflation"],
            "unit": "%",
            "model": inflation["model"],
            "model_status": inflation["model_status"],
            "training_period": (
                f"{inflation['training_start_year']}–"
                f"{inflation['training_end_year']}"
            ),
            "training_observations": inflation["training_observations"],
            "observation_status": inflation["observation_status"],
        },
        {
            "indicator": "Exchange Rate Depreciation",
            "year": exchange_rate["forecast_year"],
            "forecast": exchange_rate["predicted_depreciation"],
            "unit": "%",
            "model": exchange_rate["model"],
            "model_status": exchange_rate["model_status"],
            "training_period": (
                f"{exchange_rate['training_start_year']}–"
                f"{exchange_rate['training_end_year']}"
            ),
            "training_observations": exchange_rate["training_observations"],
            "observation_status": exchange_rate["observation_status"],
        },
    ]

    return forecast_snapshot


# ============================================================
# STEP 4: VERIFY REQUIRED INPUT FILES
# ============================================================

def verify_report_files():

    required_files = [
        RISK_DATA_FILE,
        ANOMALY_DATA_FILE,
        GDP_EVALUATION_FILE,
        INFLATION_EVALUATION_FILE,
        EXCHANGE_EVALUATION_FILE,
    ]

    for assessment in ASSESSMENT_FILES:
        required_files.append(assessment["file"])

    missing_files = [
        str(file_path)
        for file_path in required_files
        if not file_path.exists()
    ]

    if missing_files:

        print("\nMISSING REPORT INPUT FILES")

        for file_path in missing_files:
            print(file_path)

        raise FileNotFoundError(
            "Some required report input files are missing."
        )


# ============================================================
# STEP 5: ADJUST ASSESSMENT MARKDOWN HEADING LEVELS
# ============================================================

def adjust_assessment_heading_levels(assessment_content):

    adjusted_lines = []

    inside_code_block = False

    for line in assessment_content.splitlines():

        stripped_line = line.strip()

        # Detect the beginning and ending of fenced code blocks.
        if stripped_line.startswith("```") or stripped_line.startswith("~~~"):

            inside_code_block = not inside_code_block

            adjusted_lines.append(line)

            continue

        # Do not modify headings inside code blocks.
        if inside_code_block:

            adjusted_lines.append(line)

            continue

        stripped_line = line.lstrip()

        # Check whether this line is a Markdown heading.
        if stripped_line.startswith("#"):

            heading_level = len(stripped_line) - len(
                stripped_line.lstrip("#")
            )

            # Move existing headings three levels deeper.
            if heading_level <= 3:

                indentation = len(line) - len(stripped_line)

                line = " " * indentation + "##" + stripped_line

        adjusted_lines.append(line)

    adjusted_content = "\n".join(adjusted_lines)

    return adjusted_content


# ============================================================
# STEP 6: GENERATE THE CONSOLIDATED REPORT
# ============================================================

def generate_economic_intelligence_report(
    forecasts,
    ai_commentary=None
):

    print("\nSTARTING ECONOMIC INTELLIGENCE REPORT GENERATION")

    # --------------------------------------------------------
    # 6.1 VERIFY INPUT FILES
    # --------------------------------------------------------

    verify_report_files()

    # --------------------------------------------------------
    # 6.2 GET THE CURRENT REPORTING DATE
    # --------------------------------------------------------

    reporting_date = datetime.now(
        ZoneInfo("Africa/Accra")
    ).strftime("%d %B %Y")

    # --------------------------------------------------------
    # 6.3 PREPARE THE FORECAST SNAPSHOT
    # --------------------------------------------------------

    forecast_snapshot = build_forecast_snapshot(forecasts)

    exchange_forecast = forecasts["exchange_rate"]

    # --------------------------------------------------------
    # 6.4 LOAD HISTORICAL ECONOMIC RISK DATA
    # --------------------------------------------------------

    risk_data = pd.read_csv(RISK_DATA_FILE)

    risk_data["period_end"] = pd.to_datetime(
        risk_data["period_end"]
    )

    risk_data["value"] = pd.to_numeric(
        risk_data["value"],
        errors="coerce"
    )

    print("\nECONOMIC RISK DATA LOADED")

    print("Total observations:", len(risk_data))

    latest_observations = (
        risk_data.sort_values("period_end")
        .groupby("indicator_name")
        .tail(1)
        .sort_values("indicator_name")
    )

    risk_summary = (
        risk_data.groupby(
            ["indicator_name", "risk_level"]
        )
        .size()
        .unstack(fill_value=0)
    )

    overall_risk_summary = (
        risk_data["risk_level"].value_counts()
    )

    # --------------------------------------------------------
    # 6.5 LOAD ANOMALY DETECTION RESULTS
    # --------------------------------------------------------

    anomaly_data = pd.read_csv(ANOMALY_DATA_FILE)

    total_anomalies = len(anomaly_data)

    anomaly_summary = (
        anomaly_data.groupby("indicator_name")
        .size()
    )

    robust_z_count = int(
        anomaly_data["robust_z_anomaly"].astype(bool).sum()
    )

    iqr_count = int(
        anomaly_data["iqr_anomaly"].astype(bool).sum()
    )

    iqr_only_count = int(
        (
            anomaly_data["iqr_anomaly"].astype(bool)
            &
            ~anomaly_data["robust_z_anomaly"].astype(bool)
        ).sum()
    )

    # --------------------------------------------------------
    # 6.6 LOAD FORECAST EVALUATION RESULTS
    # --------------------------------------------------------

    gdp_evaluation = pd.read_csv(GDP_EVALUATION_FILE)

    inflation_evaluation = pd.read_csv(INFLATION_EVALUATION_FILE)

    exchange_evaluation = pd.read_csv(EXCHANGE_EVALUATION_FILE)

    gdp_model = gdp_evaluation.loc[
        gdp_evaluation["model"] == "Historical Mean"
    ].iloc[0]

    inflation_model = inflation_evaluation.loc[
        inflation_evaluation["model"] == "Naive Inflation"
    ].iloc[0]

    exchange_model = exchange_evaluation.loc[
        exchange_evaluation["model"] == "Linear Regression"
    ].iloc[0]

    gdp_forecast_count = int(
        gdp_model["number_of_forecasts"]
    )

    inflation_forecast_count = int(
        inflation_model["number_of_forecasts"]
    )

    # The exchange evaluation CSV does not currently
    # contain a number_of_forecasts column.
    # The documented evaluation period is 2011–2025.

    exchange_forecast_count = 15

    # --------------------------------------------------------
    # 6.7 START BUILDING THE REPORT
    # --------------------------------------------------------

    report_sections = []

    report_sections.append(
        "# Ghana Macroeconomic Intelligence System\n\n"

        "# Consolidated Economic Intelligence Report\n\n"

        f"**Reporting date: {reporting_date}**\n\n"

        "## 1. Executive Overview\n\n"

        "This report presents an integrated assessment of "
        "Ghana's macroeconomic indicators using historical "
        "economic observations, experimental forecasting "
        "benchmarks, statistical anomaly detection and "
        "historical risk classification.\n\n"

        "The report consolidates five analytical components: "
        "GDP growth forecasting, inflation forecasting, "
        "exchange-rate forecasting, anomaly detection and "
        "economic risk analysis.\n\n"

        f"The historical risk dataset contains "
        f"**{len(risk_data):,} observations** across "
        f"**{risk_data['indicator_name'].nunique()} indicators**.\n\n"

        f"The anomaly detection component identified "
        f"**{total_anomalies} statistically flagged observations**.\n\n"

        "Three experimental benchmark forecasts are presented. "
        "These estimates are based on historical statistical "
        "models and must not be interpreted as official "
        "forecasts or guaranteed economic outcomes.\n\n"

        "**Data quality notice:** The selected World Bank "
        "observations have an Unclassified status. They should "
        "not be represented as independently verified actual "
        "economic observations.\n"
    )

    # --------------------------------------------------------
    # 6.8 ADD LATEST ECONOMIC OBSERVATIONS
    # --------------------------------------------------------

    report_sections.append(
        "\n## 2. Latest Available Economic Observations\n\n"

        "| Indicator | Observation Date | Value | Risk Level | Status |\n"
        "|---|---|---:|---|---|\n"
    )

    for _, row in latest_observations.iterrows():

        indicator = row["indicator_name"]

        observation_date = row["period_end"].strftime("%Y-%m-%d")

        value = row["value"]

        risk_level = row["risk_level"]

        status = row["observation_status"]

        report_sections.append(
            f"| {indicator} | {observation_date} | "
            f"{value:.4f} | {risk_level} | {status} |\n"
        )

    # --------------------------------------------------------
    # 6.9 ADD CURRENT FORECAST SUMMARY
    # --------------------------------------------------------

    report_sections.append(
        "\n## 3. Experimental Economic Forecast Summary\n\n"

        "The following estimates are supplied by the "
        "backend forecast services during this report run.\n\n"

        "| Indicator | Forecast Year | Estimate | Model | Model Status | Training Period | Training Observations | Data Status |\n"
        "|---|---:|---:|---|---|---|---:|---|\n"
    )

    for forecast in forecast_snapshot:

        report_sections.append(
            f"| {forecast['indicator']} | "
            f"{forecast['year']} | "
            f"{forecast['forecast']:.4f}{forecast['unit']} | "
            f"{forecast['model']} | "
            f"{forecast['model_status']} | "
            f"{forecast['training_period']} | "
            f"{forecast['training_observations']} | "
            f"{forecast['observation_status']} |\n"
        )

    # --------------------------------------------------------
    # 6.10 ADD IMPLIED EXCHANGE RATE
    # --------------------------------------------------------

    predicted_exchange_rate = exchange_forecast[
        "predicted_exchange_rate"
    ]

    latest_exchange_rate = exchange_forecast[
        "latest_exchange_rate"
    ]

    report_sections.append(
        "\n### Implied Exchange Rate\n\n"

        f"The exchange-rate benchmark produces an implied "
        f"annual exchange-rate level of "
        f"**GHS {predicted_exchange_rate:.4f} per US dollar** "
        f"for {exchange_forecast['forecast_year']}, compared "
        f"with the latest available annual observation of "
        f"GHS {latest_exchange_rate:.4f} per US dollar.\n\n"

        "This implied level is derived from the forecast "
        "depreciation rate. It is not an independently "
        "estimated exchange-rate forecast.\n\n"

        "**Interpretation:** These forecasts are experimental "
        "statistical benchmarks. They do not incorporate all "
        "macroeconomic drivers, policy changes or unexpected "
        "economic shocks.\n"
    )

    # --------------------------------------------------------
    # 6.11 ADD AI ECONOMIC COMMENTARY
    # --------------------------------------------------------

    report_sections.append(
        "\n## 4. AI-Assisted Economic Commentary\n\n"
    )

    if ai_commentary:

        report_sections.append(
            ai_commentary.strip() + "\n\n"
        )

    else:

        report_sections.append(
            "AI economic commentary was not supplied for "
            "this report generation run.\n\n"
        )

    report_sections.append(
        "**Important:** This commentary is AI-assisted "
        "interpretation of quantitative results. The supplied "
        "data, observation classifications and model outputs "
        "remain the authoritative inputs to this report.\n"
    )

    # --------------------------------------------------------
    # 6.12 ADD FORECAST MODEL EVALUATION
    # --------------------------------------------------------

    report_sections.append(
        "\n## 5. Historical Forecast Model Evaluation\n\n"

        "The following table summarises the preferred model "
        "from each historical expanding-window evaluation.\n\n"

        "| Indicator | Preferred Model | Evaluation Period | Forecasts | MAE | RMSE |\n"
        "|---|---|---|---:|---:|---:|\n"
    )

    evaluation_rows = [
        (
            "GDP Growth",
            gdp_model,
            "2011–2024",
            gdp_forecast_count,
        ),
        (
            "Inflation",
            inflation_model,
            "2011–2025",
            inflation_forecast_count,
        ),
        (
            "Exchange Rate",
            exchange_model,
            "2011–2025",
            exchange_forecast_count,
        ),
    ]

    for indicator, model, evaluation_period, forecast_count in evaluation_rows:

        mae = float(model["mae"])

        rmse = float(model["rmse"])

        report_sections.append(
            f"| {indicator} | {model['model']} | "
            f"{evaluation_period} | {forecast_count} | "
            f"{mae:.4f} | {rmse:.4f} |\n"
        )

    report_sections.append(
        "\n**Metric interpretation:** Mean Absolute Error (MAE) "
        "measures the average absolute forecast error. "
        "Root Mean Squared Error (RMSE) gives greater weight "
        "to larger forecast errors. Lower values indicate "
        "better historical forecast accuracy.\n\n"

        "**Evaluation caveat:** GDP evaluation uses 14 forecasts "
        "from 2011–2024. Its current benchmark forecast uses "
        "the full historical GDP growth series. The evaluation "
        "sample and forecast training sample are therefore different.\n\n"

        "The exchange-rate model performed best among the "
        "tested alternatives according to MAE and RMSE. "
        "However, its historical errors remain substantial. "
        "None of the benchmark models should be treated as "
        "production-grade forecasting systems.\n"
    )

    # --------------------------------------------------------
    # 6.13 ADD HISTORICAL RISK CLASSIFICATION
    # --------------------------------------------------------

    report_sections.append(
        "\n## 6. Historical Economic Risk Classification\n\n"

        "| Indicator | High Risk | Moderate Risk | Low Risk |\n"
        "|---|---:|---:|---:|\n"
    )

    for indicator, row in risk_summary.iterrows():

        high = int(row.get("High Risk", 0))

        moderate = int(row.get("Moderate Risk", 0))

        low = int(row.get("Low Risk", 0))

        report_sections.append(
            f"| {indicator} | {high} | {moderate} | {low} |\n"
        )

    report_sections.append(
        "\n### Overall Risk Classification\n\n"

        "| Risk Level | Observations |\n"
        "|---|---:|\n"
    )

    for level in ["High Risk", "Moderate Risk", "Low Risk"]:

        count = int(overall_risk_summary.get(level, 0))

        report_sections.append(
            f"| {level} | {count} |\n"
        )

    report_sections.append(
        "\nThe classifications represent historical observations "
        "assessed using the project's provisional analytical "
        "thresholds. They do not constitute official government "
        "or central-bank risk ratings.\n"
    )

    # --------------------------------------------------------
    # 6.14 ADD ANOMALY DETECTION SUMMARY
    # --------------------------------------------------------

    report_sections.append(
        "\n## 7. Statistical Anomaly Detection\n\n"

        f"The anomaly detection process identified "
        f"**{total_anomalies} flagged observations** "
        "across three economic indicators.\n\n"

        "| Indicator | Flagged Observations |\n"
        "|---|---:|\n"
    )

    for indicator, count in anomaly_summary.items():

        report_sections.append(
            f"| {indicator} | {int(count)} |\n"
        )

    report_sections.append(
        "\n### Detection Method Summary\n\n"

        "| Detection Method | Flagged Observations |\n"
        "|---|---:|\n"

        f"| Robust Z-score | {robust_z_count} |\n"
        f"| Interquartile Range (IQR) | {iqr_count} |\n"

        f"\nThe combined anomaly dataset contains "
        f"{total_anomalies} unique flagged observations. "
        f"The IQR method identified {iqr_count}, while the "
        f"Robust Z-score method identified {robust_z_count}. "
        f"The IQR-only count was {iqr_only_count}.\n\n"

        "An anomaly flag indicates a statistically unusual "
        "historical observation. It does not independently "
        "establish an economic crisis, data error or the "
        "underlying cause of an economic movement.\n"
    )

    # --------------------------------------------------------
    # 6.15 INCLUDE THE FIVE ORIGINAL ASSESSMENTS
    # --------------------------------------------------------

    report_sections.append(
        "\n---\n\n"

        "## 8. Analytical Assessment Appendices\n\n"

        "The following appendices preserve the original "
        "component assessments used in this consolidated report. "
        "They provide additional methodology, model evaluation "
        "results and analytical limitations.\n"
    )

    appendix_letters = ["A", "B", "C", "D", "E"]

    for index, assessment in enumerate(ASSESSMENT_FILES):

        # Read the original assessment.
        assessment_content = assessment["file"].read_text(
            encoding="utf-8"
        )

        # Adjust its internal Markdown heading levels.
        adjusted_content = adjust_assessment_heading_levels(
            assessment_content
        )

        # Add the appendix to the consolidated report.
        report_sections.append(
            f"\n---\n\n"
            f"### Appendix {appendix_letters[index]} — "
            f"{assessment['title']}\n\n"
            f"{adjusted_content}\n"
        )

    # --------------------------------------------------------
    # 6.16 ADD CONSOLIDATED LIMITATIONS
    # --------------------------------------------------------

    report_sections.append(
        "\n---\n\n"

        "## 9. Consolidated Limitations\n\n"

        "The following limitations apply to the findings "
        "presented in this report:\n\n"

        "1. The selected World Bank observations have an "
        "Unclassified status and have not been represented "
        "as independently verified actual data.\n"

        "2. The selected macroeconomic indicators are annual "
        "and may not capture short-term developments.\n"

        "3. Forecast estimates are experimental statistical "
        "benchmarks rather than official economic projections.\n"

        "4. Historical forecast evaluation results do not "
        "guarantee future forecast accuracy.\n"

        "5. GDP evaluation and its current forecast use different "
        "training and evaluation samples.\n"

        "6. Risk classification thresholds are provisional "
        "analytical assumptions, not official policy targets.\n"

        "7. Statistical anomaly detection identifies unusual "
        "observations but does not establish their causes.\n"

        "8. The report does not represent a complete assessment "
        "of every Ghanaian economic vulnerability.\n"

        "9. The latest available observation is not necessarily "
        "the latest verified economic data.\n"

        "10. Forecast results should be refreshed when the "
        "underlying observations or forecast services are updated.\n"
    )

    # --------------------------------------------------------
    # 6.17 ADD THE OVERALL CONCLUSION
    # --------------------------------------------------------

    report_sections.append(
        "\n---\n\n"

        "## 10. Overall Conclusion\n\n"

        "The Ghana Macroeconomic Intelligence System has "
        "integrated historical economic data, experimental "
        "forecasting benchmarks, anomaly detection, historical "
        "risk classification and AI-assisted commentary into "
        "a consolidated analytical reporting process.\n\n"

        "The platform provides a foundation for monitoring "
        "GDP growth, inflation and exchange-rate movements, "
        "identifying unusual historical observations and "
        "summarising economic risk classifications.\n\n"

        "Further development should prioritise data verification, "
        "more frequent economic observations, broader economic "
        "drivers, forecast monitoring and automated report "
        "generation.\n\n"

        "**Report Status: Consolidated Economic Intelligence "
        "Report Generated.**\n"
    )

    # --------------------------------------------------------
    # 6.18 COMBINE AND SAVE THE REPORT
    # --------------------------------------------------------

    final_report = "".join(report_sections)

    REPORT_FILE.write_text(
        final_report,
        encoding="utf-8"
    )

    # --------------------------------------------------------
    # 6.19 DISPLAY GENERATION SUMMARY
    # --------------------------------------------------------

    print("\nCONSOLIDATED ECONOMIC INTELLIGENCE REPORT GENERATED")

    print("Report:", REPORT_FILE)

    print("\nREPORT SUMMARY")

    print("Reporting date:", reporting_date)

    print("Historical observations:", len(risk_data))

    print("Indicators:", risk_data["indicator_name"].nunique())

    print("Anomaly flags:", total_anomalies)

    print("Robust Z-score flags:", robust_z_count)

    print("IQR flags:", iqr_count)

    print("Assessment appendices:", len(ASSESSMENT_FILES))

    print("Forecast indicators:", len(forecast_snapshot))

    print("GDP evaluation forecasts:", gdp_forecast_count)

    print("Inflation evaluation forecasts:", inflation_forecast_count)

    print("Exchange-rate evaluation forecasts:", exchange_forecast_count)

    print("AI commentary included:", bool(ai_commentary))

    print("\nREPORT SIZE")

    print("Characters:", len(final_report))

    print("\nREPORT GENERATION COMPLETED SUCCESSFULLY")

    return REPORT_FILE


# ============================================================
# STEP 7: PREVENT AUTOMATIC EXECUTION ON IMPORT
# ============================================================

if __name__ == "__main__":

    print(
        "This module must be called with forecast results "
        "from the backend orchestration service."
    )
