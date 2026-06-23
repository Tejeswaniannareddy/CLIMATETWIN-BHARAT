from fastapi import APIRouter
from pydantic import BaseModel

from backend.ml.prediction_pipeline import PredictionPipeline

router = APIRouter()

pipeline = PredictionPipeline()


class AQIRequest(BaseModel):
    pm25: float
    pm10: float
    no2: float
    so2: float


@router.post("/predict")
def predict_aqi(payload: AQIRequest):
    features = [
        payload.pm25,
        payload.pm10,
        payload.no2,
        payload.so2
    ]

    prediction = pipeline.predict_aqi(features)

    return {
        "success": True,
        "risk_type": "AQI",
        "risk_score": round(float(prediction), 2),
        "risk_category": pipeline.risk_category(prediction)
    }


@router.get("/sample")
def sample_payload():
    return {
        "pm25": 120,
        "pm10": 180,
        "no2": 55,
        "so2": 20
    }