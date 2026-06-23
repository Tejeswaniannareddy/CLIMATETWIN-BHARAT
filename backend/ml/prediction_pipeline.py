from pathlib import Path

import joblib
import pandas as pd


class PredictionPipeline:
    def __init__(self):
        self.models = {
            "flood": self._load_model(
                "backend/models/flood_model.pkl"
            ),
            "drought": self._load_model(
                "backend/models/drought_model.pkl"
            ),
            "heatwave": self._load_model(
                "backend/models/heatwave_model.pkl"
            ),
            "aqi": self._load_model(
                "backend/models/aqi_model.pkl"
            )
        }

    @staticmethod
    def _load_model(model_path: str):
        path = Path(model_path)

        if not path.exists():
            return None

        return joblib.load(path)

    @staticmethod
    def _prepare_input(payload: dict) -> pd.DataFrame:
        df = pd.DataFrame([payload])
        df = pd.get_dummies(df)
        return df

    def predict(
        self,
        model_name: str,
        payload: dict
    ) -> dict:

        if model_name not in self.models:
            raise ValueError(
                f"Unsupported model: {model_name}"
            )

        model = self.models[model_name]

        if model is None:
            raise FileNotFoundError(
                f"Model not available: {model_name}"
            )

        features = self._prepare_input(payload)

        try:
            prediction = float(
                model.predict(features)[0]
            )
        except Exception:
            prediction = 0.0

        risk_score = max(
            0.0,
            min(
                100.0,
                round(prediction, 2)
            )
        )

        return {
            "risk_type": model_name,
            "prediction": prediction,
            "risk_score": risk_score,
            "risk_level": self.risk_level(
                risk_score
            )
        }

    @staticmethod
    def risk_level(score: float) -> str:
        if score >= 80:
            return "Critical"

        if score >= 60:
            return "High"

        if score >= 40:
            return "Moderate"

        return "Low"

    def predict_flood(self, payload: dict):
        return self.predict("flood", payload)

    def predict_drought(self, payload: dict):
        return self.predict("drought", payload)

    def predict_heatwave(self, payload: dict):
        return self.predict("heatwave", payload)

    def predict_aqi(self, payload: dict):
        return self.predict("aqi", payload)