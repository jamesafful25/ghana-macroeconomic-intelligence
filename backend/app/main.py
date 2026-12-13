
from fastapi import FastAPI

from app.core.config import APP_NAME, APP_VERSION

from app.api.v1.endpoints.indicators import router as indicators_router
from app.api.v1.endpoints.data_sources import router as data_sources_router
from app.api.v1.endpoints.observations import router as observations_router
from app.api.v1.endpoints.data_ingestion import router as data_ingestion_router
from app.api.v1.endpoints.ingestion_logs import router as ingestion_logs_router
from app.api.v1.endpoints.imf_ingestion import router as imf_ingestion_router
from app.api.v1.endpoints.fred_ingestion import router as fred_ingestion_router
from app.api.v1.endpoints.statsgh_ingestion import router as statsgh_ingestion_router
from app.api.v1.endpoints.reports import router as reports_router
from app.api.v1.endpoints.gdp_forecast import router as gdp_forecast_router
from app.api.v1.endpoints.inflation_forecast import router as inflation_forecast_router
from app.api.v1.endpoints.exchange_rate_forecast import router as exchange_rate_forecast_router
from app.api.v1.endpoints.anomaly_detection import router as anomaly_detection_router
from app.api.v1.endpoints.risk_analysis import router as risk_analysis_router
from app.api.v1.endpoints.analysis import router as analysis_router

app = FastAPI(
    title=APP_NAME,
    description="An API for collecting, processing, analysing and serving Ghana's macroeconomic data.",
    version=APP_VERSION
)


# Health check endpoint
@app.get("/health")
def health_check():

    response = {
        "status": "healthy",
        "application": APP_NAME
    }

    return response


# Register economic indicator endpoints
app.include_router(indicators_router, prefix="/api/v1")

app.include_router(data_sources_router, prefix="/api/v1")

app.include_router(observations_router, prefix="/api/v1")

app.include_router(data_ingestion_router, prefix="/api/v1")

app.include_router(ingestion_logs_router, prefix="/api/v1")

app.include_router(imf_ingestion_router, prefix="/api/v1")

app.include_router(fred_ingestion_router, prefix="/api/v1")

app.include_router(statsgh_ingestion_router, prefix="/api/v1")

app.include_router(reports_router, prefix="/api/v1")

app.include_router(gdp_forecast_router, prefix="/api/v1")

app.include_router(inflation_forecast_router, prefix="/api/v1")

app.include_router(exchange_rate_forecast_router, prefix="/api/v1")

app.include_router(anomaly_detection_router, prefix="/api/v1")

app.include_router(risk_analysis_router, prefix="/api/v1")

app.include_router(analysis_router, prefix="/api/v1")