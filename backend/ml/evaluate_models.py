from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


MODEL_CONFIG = {
    "flood": {
        "model": "backend/models/flood_model.pkl",
        "dataset": "data/processed/flood_dataset.csv",
        "target": "flood_risk"
    },
    "drought": {
        "model": "backend/models/drought_model.pkl",
        "dataset": "data/processed/drought_dataset.csv",
        "target": "drought_risk"
    },
    "heatwave": {
        "model": "backend/models/heatwave_model.pkl",
        "dataset": "data/processed/heatwave_dataset.csv",
        "target": "heatwave_risk"
    },
    "aqi": {
        "model": "backend/models/aqi_model.pkl",
        "dataset": "data/processed/aqi_dataset.csv",
        "target": "aqi_risk"
    }
}


def evaluate_model(model_name: str) -> dict:
    if model_name not in MODEL_CONFIG:
        raise ValueError(f"Unsupported model: {model_name}")

    config = MODEL_CONFIG[model_name]

    if not Path(config["model"]).exists():
        raise FileNotFoundError(config["model"])

    model = joblib.load(config["model"])

    dataset = pd.read_csv(config["dataset"])

    y = dataset[config["target"]]
    X = dataset.drop(columns=[config["target"]])

    X = pd.get_dummies(X, drop_first=True)

    predictions = model.predict(X)

    return {
        "model": model_name,
        "mae": float(
            mean_absolute_error(y, predictions)
        ),
        "mse": float(
            mean_squared_error(y, predictions)
        ),
        "r2": float(
            r2_score(y, predictions)
        )
    }


def evaluate_all_models() -> dict:
    results = {}

    for model_name in MODEL_CONFIG:
        try:
            results[model_name] = evaluate_model(model_name)
        except Exception as exc:
            results[model_name] = {
                "error": str(exc)
            }

    return results


if __name__ == "__main__":
    import json

    print(
        json.dumps(
            evaluate_all_models(),
            indent=2
        )
    )