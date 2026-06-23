from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


MODEL_PATH = "backend/models/heatwave_model.pkl"
DATASET_PATH = "data/processed/heatwave_dataset.csv"


def train_heatwave_model():
    dataset = pd.read_csv(DATASET_PATH)

    target_column = "heatwave_risk"

    if target_column not in dataset.columns:
        raise ValueError(
            f"Target column '{target_column}' not found."
        )

    X = dataset.drop(columns=[target_column])
    y = dataset[target_column]

    X = pd.get_dummies(X, drop_first=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=300,
        max_depth=15,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    metrics = {
        "mae": float(
            mean_absolute_error(y_test, predictions)
        ),
        "r2": float(
            r2_score(y_test, predictions)
        )
    }

    Path(MODEL_PATH).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(model, MODEL_PATH)

    return {
        "model_path": MODEL_PATH,
        "metrics": metrics
    }


if __name__ == "__main__":
    result = train_heatwave_model()
    print(result)