from fastapi import APIRouter
from pydantic import BaseModel

from backend.ml.prediction_pipeline import PredictionPipeline

router = APIRouter()

pipeline = PredictionPipeline()


class HeatwaveRequest(BaseModel):
    temperature: float
    humidity: float
    wind_speed: float
    heat_index: float


@router.post("/predict")
def predict_heatwave(payload: HeatwaveRequest):
    features = [
        payload.temperature,
        payload.humidity,
        payload.wind_speed,
        payload.heat_index
    ]

    prediction = pipeline.predict_heatwave(features)

    return {
        "success": True,
        "risk_type": "Heatwave",
        "risk_score": round(float(prediction), 2),
        "risk_category": pipeline.risk_category(prediction)
    }


@router.get("/sample")
def sample_payload():
    return {
        "temperature": 46,
        "humidity": 65,
        "wind_speed": 8,
        "heat_index": 52
    }