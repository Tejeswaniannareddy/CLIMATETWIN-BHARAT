# backend/api/__init__.py
"""
ClimateTwin-Bharat API Package
"""

from backend.api.climate_api import router as climate_router
from backend.api.flood_api import router as flood_router
from backend.api.drought_api import router as drought_router
from backend.api.heatwave_api import router as heatwave_router
from backend.api.aqi_api import router as aqi_router
from backend.api.prediction_api import router as prediction_router
from backend.api.report_api import router as report_router
from backend.api.chatbot_api import router as chatbot_router

__all__ = [
    "climate_router",
    "flood_router",
    "drought_router",
    "heatwave_router",
    "aqi_router",
    "prediction_router",
    "report_router",
    "chatbot_router",
]