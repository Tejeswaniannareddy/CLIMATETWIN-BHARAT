from fastapi import APIRouter

from backend.api.climate_api import router as climate_router
from backend.api.flood_api import router as flood_router
from backend.api.drought_api import router as drought_router
from backend.api.heatwave_api import router as heatwave_router
from backend.api.aqi_api import router as aqi_router
from backend.api.prediction_api import router as prediction_router
from backend.api.report_api import router as report_router
from backend.api.chatbot_api import router as chatbot_router

api_router = APIRouter(prefix="/api")

api_router.include_router(
    climate_router,
    prefix="/climate",
    tags=["Climate"]
)

api_router.include_router(
    flood_router,
    prefix="/flood",
    tags=["Flood"]
)

api_router.include_router(
    drought_router,
    prefix="/drought",
    tags=["Drought"]
)

api_router.include_router(
    heatwave_router,
    prefix="/heatwave",
    tags=["Heatwave"]
)

api_router.include_router(
    aqi_router,
    prefix="/aqi",
    tags=["AQI"]
)

api_router.include_router(
    prediction_router,
    prefix="/prediction",
    tags=["Predictions"]
)

api_router.include_router(
    report_router,
    prefix="/report",
    tags=["Reports"]
)

api_router.include_router(
    chatbot_router,
    prefix="/chatbot",
    tags=["Chatbot"]
)