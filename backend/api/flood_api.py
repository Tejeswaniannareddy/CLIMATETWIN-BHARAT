from fastapi import APIRouter
from pydantic import BaseModel

from backend.ml.prediction_pipeline import PredictionPipeline

router = APIRouter()

pipeline = PredictionPipeline()


class FloodRequest(BaseModel):
    rainfall: float
    river_level: float
    humidity: float
    soil_moisture: float


@router.post("/predict")
def predict_flood(payload: FloodRequest):
    features = [
        payload.rainfall,
        payload.river_level,
        payload.humidity,
        payload.soil_moisture
    ]

    prediction = pipeline.predict_flood(features)

    return {
        "success": True,
        "risk_type": "Flood",
        "risk_score": round(float(prediction), 2),
        "risk_category": pipeline.risk_category(prediction)
    }


@router.get("/sample")
def sample_payload():
    return {
        "rainfall": 220,
        "river_level": 8.5,
        "humidity": 88,
        "soil_moisture": 72
    }