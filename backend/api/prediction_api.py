from fastapi import APIRouter
from pydantic import BaseModel

from backend.ml.prediction_pipeline import PredictionPipeline

router = APIRouter()

pipeline = PredictionPipeline()


class MultiRiskRequest(BaseModel):
    rainfall: float
    river_level: float
    humidity: float
    soil_moisture: float
    temperature: float
    wind_speed: float
    heat_index: float
    pm25: float
    pm10: float
    no2: float
    so2: float


@router.post("/all")
def predict_all(payload: MultiRiskRequest):
    flood_score = pipeline.predict_flood([
        payload.rainfall,
        payload.river_level,
        payload.humidity,
        payload.soil_moisture
    ])

    drought_score = pipeline.predict_drought([
        payload.rainfall,
        payload.temperature,
        payload.soil_moisture,
        payload.humidity
    ])

    heatwave_score = pipeline.predict_heatwave([
        payload.temperature,
        payload.humidity,
        payload.wind_speed,
        payload.heat_index
    ])

    aqi_score = pipeline.predict_aqi([
        payload.pm25,
        payload.pm10,
        payload.no2,
        payload.so2
    ])

    return {
        "success": True,
        "predictions": {
            "flood": {
                "score": round(float(flood_score), 2),
                "category": pipeline.risk_category(flood_score)
            },
            "drought": {
                "score": round(float(drought_score), 2),
                "category": pipeline.risk_category(drought_score)
            },
            "heatwave": {
                "score": round(float(heatwave_score), 2),
                "category": pipeline.risk_category(heatwave_score)
            },
            "aqi": {
                "score": round(float(aqi_score), 2),
                "category": pipeline.risk_category(aqi_score)
            }
        }
    }