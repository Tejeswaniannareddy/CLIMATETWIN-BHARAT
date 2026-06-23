from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ChatRequest(BaseModel):
    query: str


class ClimateAssistant:
    def get_response(self, query: str) -> str:
        text = query.lower()

        if "flood" in text:
            return (
                "Flood risk increases with heavy rainfall, "
                "high river levels, and saturated soil."
            )

        if "drought" in text:
            return (
                "Drought risk increases when rainfall is low "
                "and temperatures remain high."
            )

        if "heatwave" in text:
            return (
                "Heatwave conditions occur when prolonged "
                "high temperatures combine with humidity."
            )

        if "aqi" in text or "air quality" in text:
            return (
                "AQI risk depends on PM2.5, PM10, NO2, "
                "SO2 and other pollutants."
            )

        if "climate" in text:
            return (
                "ClimateTwin-Bharat provides climate risk "
                "assessment, prediction, and reporting."
            )

        return (
            "I can help with flood, drought, heatwave, "
            "AQI, climate risk, and environmental insights."
        )


assistant_engine = ClimateAssistant()


@router.post("/query")
def chatbot_query(payload: ChatRequest):
    response = assistant_engine.get_response(
        payload.query
    )

    return {
        "success": True,
        "query": payload.query,
        "response": response
    }


@router.get("/health")
def chatbot_health():
    return {
        "status": "online",
        "assistant": "Climate Assistant"
    }