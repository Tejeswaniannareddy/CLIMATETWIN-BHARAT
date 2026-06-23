"""
Global constants used across ClimateTwin-Bharat.
"""

APP_NAME = "ClimateTwin-Bharat"
APP_VERSION = "1.0.0"

FLOOD = "flood"
DROUGHT = "drought"
HEATWAVE = "heatwave"
AQI = "aqi"

RISK_TYPES = [
    FLOOD,
    DROUGHT,
    HEATWAVE,
    AQI
]

LOW_RISK_THRESHOLD = 40
MODERATE_RISK_THRESHOLD = 60
HIGH_RISK_THRESHOLD = 80

RISK_LEVELS = {
    "low": (0, 39.99),
    "moderate": (40, 59.99),
    "high": (60, 79.99),
    "critical": (80, 100)
}

MODEL_PATHS = {
    FLOOD: "backend/models/flood_model.pkl",
    DROUGHT: "backend/models/drought_model.pkl",
    HEATWAVE: "backend/models/heatwave_model.pkl",
    AQI: "backend/models/aqi_model.pkl"
}

DATASET_PATHS = {
    "climate": "data/raw/climate_data.csv",
    "rainfall": "data/raw/rainfall_data.csv",
    "aqi": "data/raw/aqi_data.csv",
    "satellite": "data/raw/satellite_data.csv",
    FLOOD: "data/processed/flood_dataset.csv",
    DROUGHT: "data/processed/drought_dataset.csv",
    HEATWAVE: "data/processed/heatwave_dataset.csv",
    AQI: "data/processed/aqi_dataset.csv"
}

DEFAULT_RECOMMENDATIONS = {
    FLOOD: [
        "Monitor rainfall forecasts.",
        "Keep emergency supplies ready."
    ],
    DROUGHT: [
        "Conserve water resources.",
        "Monitor reservoir levels."
    ],
    HEATWAVE: [
        "Stay hydrated.",
        "Avoid outdoor activity during peak heat."
    ],
    AQI: [
        "Reduce exposure to polluted air.",
        "Monitor local AQI advisories."
    ]
}

API_PREFIX = "/api"

INDIA_CENTER = {
    "latitude": 22.9734,
    "longitude": 78.6569,
    "zoom": 5
}