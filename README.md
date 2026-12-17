# Ghana Macroeconomic Intelligence System

An integrated economic data and intelligence platform for Ghana, combining macroeconomic data collection, interactive visualisation, statistical forecasting, anomaly detection, economic risk analysis and automated reporting.

## Overview

The Ghana Macroeconomic Intelligence System collects and analyses macroeconomic indicators from multiple sources and presents the results through a web-based dashboard and a FastAPI backend.

The platform is designed to support the monitoring and interpretation of Ghana's economic conditions through historical data, analytical models and consolidated economic reports.

## Key Features

### 1. Macroeconomic Dashboard
- Interactive monitoring of Ghana's key economic indicators.
- Historical economic data visualisation.
- GDP growth, inflation and exchange-rate analysis.
- Economic indicator and data-source monitoring.

### 2. Economic Data Integration
The system integrates data from the following sources:

- World Bank
- International Monetary Fund (IMF)
- Federal Reserve Economic Data (FRED)
- Ghana Statistical Service (StatsGH)

Data ingestion services collect and store economic observations for subsequent analysis.

### 3. GDP Growth Analysis and Forecasting
- Historical GDP growth analysis.
- GDP driver and correlation analysis.
- Growth regime analysis.
- Regression-based analysis and benchmark model comparisons.
- Forecast evaluation using MAE and RMSE.

### 4. Inflation Analysis and Forecasting
- Historical inflation monitoring.
- Inflation trend analysis.
- Experimental benchmark forecasting.
- Forecast error analysis and model evaluation.

### 5. Exchange-Rate Analysis and Forecasting
- Historical exchange-rate monitoring.
- Exchange-rate movement analysis.
- Experimental depreciation forecasting.
- Implied exchange-rate calculations.
- Forecast error evaluation.

### 6. Economic Anomaly Detection
Statistical anomaly detection identifies unusual observations in selected macroeconomic indicators.

The analytical outputs include:
- Flagged economic observations.
- Prepared anomaly-detection datasets.
- Anomaly detection results.
- Final assessment reports.

### 7. Economic Risk Analysis
The system evaluates historical economic observations and classifies selected indicators into:
- High Risk
- Moderate Risk
- Low Risk

Risk assessments cover GDP growth, inflation and exchange-rate movements.

### 8. Economic Intelligence Reporting
The platform generates consolidated economic intelligence reports containing:
- Latest available economic observations.
- Experimental forecast estimates.
- Historical model evaluation.
- Economic risk classifications.
- Statistical anomaly findings.
- Economic commentary where available.

Reports are generated in Markdown and PDF formats.

[View the sample economic intelligence report](ml/outputs/ghana_economic_intelligence_report.pdf)

### 9. n8n Workflow Automation
An n8n workflow is included for automating the economic intelligence reporting process.

The exported workflow supports scheduled and manual execution. It is configured for the Africa/Accra timezone, with a daily scheduled trigger.

Gmail OAuth credentials must be configured separately in n8n before email delivery can operate.

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | MySQL |
| ORM and migrations | SQLAlchemy, Alembic |
| Frontend | React, Vite |
| Styling | Tailwind CSS |
| Data visualisation | Recharts |
| Machine learning and analysis | Python, statistical and regression-based models |
| Automation | n8n |
| AI integration | OpenAI API |
| Reporting | Markdown, PDF |

## Project Structure

```text
ghana-macroeconomic-intelligence/
│
├── automation/
│   └── economic_intelligence_workflow.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── alembic/
│   └── requirements.txt
│
├── docs/
│   ├── dashboard screenshots
│   ├── economic analysis screenshots
│   ├── anomaly detection screenshots
│   └── reporting and automation screenshots
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
│
├── ml/
│   ├── data/
│   ├── evaluation/
│   ├── exploration/
│   ├── models/
│   ├── preprocessing/
│   ├── reports/
│   └── outputs/
│
├── reports/
├── reports.py
├── .env.example
├── .gitignore
└── README.md
```

## Dashboard Screenshots

### Main Dashboard

![Macroeconomic Dashboard](docs/dashboard1.png)

### GDP Analysis

![GDP Analysis](docs/gdp-analysis1.png)

### Inflation Analysis

![Inflation Analysis](docs/inflation1.png)

### Exchange-Rate Analysis

![Exchange Rate Analysis](docs/exchangerate1.png)

### Anomaly Detection

![Anomaly Detection](docs/anomaly1.png)

### Economic Risk Analysis

![Economic Risk Analysis](docs/economicrisk1.png)

### Automated Reporting

![Reporting Automation](docs/automation1.png)

### Economic Intelligence Report

![Economic Intelligence Report](docs/report1.png)

## Configuration

The application uses environment variables for database connectivity and external API integrations.

1. Clone the repository.
2. Create a local `.env` file using `.env.example` as a template.
3. Configure your MySQL database.
4. Supply the required FRED and OpenAI API keys.
5. Install the backend and frontend dependencies.
6. Configure the n8n workflow and its credentials separately.

**Important:** Never commit your `.env` file, API keys, database passwords or other credentials.

## Analytical Limitations

The forecasting components currently use experimental statistical benchmarks. These are intended for analytical exploration and historical model comparison, not as official economic forecasts.

Other considerations:

- Forecast accuracy varies by indicator and evaluation period.
- Historical evaluation results do not guarantee future predictive performance.
- Some source observations may have an Unclassified data status and should not automatically be interpreted as verified actual observations.
- External data-source availability may affect ingestion.
- AI-assisted commentary may not be available in every report generation.
- Email delivery requires valid and configured Gmail OAuth credentials in n8n.

## Future Development

Potential extensions include:

- Additional macroeconomic indicators and data sources.
- More advanced forecasting models.
- Improved predictive model evaluation.
- Expanded economic risk analytics.
- More comprehensive automated reporting and distribution.
- Additional AI-assisted economic interpretation.

## Disclaimer

This platform is an analytical and educational project. Its forecasts, risk classifications and statistical outputs are not official government or institutional projections, investment recommendations or guarantees of future economic outcomes.

## Author

**James Afful**

**Full-Stack Developer | DevOps & Cloud Engineer | AI Automation Engineer | Data Scientist & Analytics | Economist & Financial Analyst**

I am a multidisciplinary technology and finance professional with experience building full-stack web applications, designing cloud infrastructure, automating business processes, developing data-driven solutions and applying economic and financial analytics to real-world problems.

I designed and developed an AI-powered Ghana Macroeconomic Intelligence System, integrating Python, FastAPI, statistical and machine learning models, multiple economic data APIs, and n8n workflow automation. The platform automates macroeconomic data collection and analysis, GDP growth, inflation and exchange-rate forecasting, anomaly detection, economic risk assessment, and the generation and distribution of consolidated economic intelligence reports in PDF and Markdown formats through automated email workflows..

### Core Technical Expertise

- **Frontend Development:** React.js, Vite, JavaScript, Tailwind CSS, HTML5, CSS3, Recharts
- **Backend Development:** Node.js, Express.js, Python, REST APIs, Sequelize
- **Cloud Engineering:** AWS, Azure, Amazon ECS, ECR, RDS, S3, CloudFront, IAM
- **DevOps & Infrastructure:** Terraform, Docker, Kubernetes, GitHub Actions, CI/CD, Infrastructure as Code
- **AI Automation Engineering:** Python-based AI automation, OpenAI API integration, workflow automation, n8n
- **Data Science & Analytics:** Python, SQL, Power BI, Predictive Analytics, Statistical Modelling, Data Visualization
- **Database Technologies:** MySQL, SQL
- **Economics & Finance:** Economic Research, Financial Modelling, Investment Analysis, Credit Risk Modelling, Corporate Finance

### Professional Links

- **GitHub:** https://github.com/jamesafful25
- **Portfolio:** https://jamesafful25.github.io/james-afful-portfolio/
- **Email:** james.afful47@gmail.com

---


Developed as a Ghana-focused macroeconomic data engineering, analytics and economic intelligence project.
