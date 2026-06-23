from datetime import datetime
import random


class ClimateTwinEngine:
    def __init__(self):
        pass

    def generate_twin_snapshot(self) -> dict:
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "temperature": round(random.uniform(25, 45), 2),
            "humidity": round(random.uniform(30, 95), 2),
            "rainfall": round(random.uniform(0, 300), 2),
            "aqi": round(random.uniform(20, 400), 2),
        }

    def calculate_climate_risk(
        self,
        temperature: float,
        humidity: float,
        rainfall: float,
        aqi: float
    ) -> float:
        score = (
            (temperature * 0.25)
            + (humidity * 0.15)
            + (rainfall * 0.30)
            + (aqi * 0.30)
        )

        return min(round(score / 2, 2), 100)

    def risk_category(self, score: float) -> str:
        if score <= 25:
            return "Low"

        if score <= 50:
            return "Moderate"

        if score <= 75:
            return "High"

        return "Severe"

    def generate_digital_twin(
        self,
        climate_data: dict
    ) -> dict:
        risk_score = self.calculate_climate_risk(
            climate_data.get("temperature", 0),
            climate_data.get("humidity", 0),
            climate_data.get("rainfall", 0),
            climate_data.get("aqi", 0)
        )

        return {
            "state": climate_data,
            "risk_score": risk_score,
            "risk_category": self.risk_category(
                risk_score
            )
        }