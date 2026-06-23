from fastapi import APIRouter
from pydantic import BaseModel

from backend.ml.prediction_pipeline import PredictionPipeline

router = APIRouter()

pipeline = PredictionPipeline()


class DroughtRequest(BaseModel):
    rainfall: float
    temperature: float
    soil_moisture: float
    humidity: float


@router.post("/predict")
def predict_drought(payload: DroughtRequest):
    features = [
        payload.rainfall,
        payload.temperature,
        payload.soil_moisture,
        payload.humidity
    ]

    prediction = pipeline.predict_drought(features)

    return {
        "success": True,
        "risk_type": "Drought",
        "risk_score": round(float(prediction), 2),
        "risk_category": pipeline.risk_category(prediction)
    }


@router.get("/sample")
def sample_payload():
    return {
        "rainfall": 25,
        "temperature": 42,
        "soil_moisture": 18,
        "humidity": 30
    }