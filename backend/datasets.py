from pathlib import Path

import pandas as pd

from backend.config import settings


class DatasetManager:
    def __init__(self):
        self.raw_path = Path(settings.raw_data_path)
        self.processed_path = Path(settings.processed_data_path)

    def load_climate_data(self) -> pd.DataFrame:
        return pd.read_csv(
            self.raw_path / "climate_data.csv"
        )

    def load_rainfall_data(self) -> pd.DataFrame:
        return pd.read_csv(
            self.raw_path / "rainfall_data.csv"
        )

    def load_aqi_data(self) -> pd.DataFrame:
        return pd.read_csv(
            self.raw_path / "aqi_data.csv"
        )

    def load_satellite_data(self) -> pd.DataFrame:
        return pd.read_csv(
            self.raw_path / "satellite_data.csv"
        )

    def load_flood_dataset(self) -> pd.DataFrame:
        return pd.read_csv(
            self.processed_path / "flood_dataset.csv"
        )

    def load_drought_dataset(self) -> pd.DataFrame:
        return pd.read_csv(
            self.processed_path / "drought_dataset.csv"
        )

    def load_heatwave_dataset(self) -> pd.DataFrame:
        return pd.read_csv(
            self.processed_path / "heatwave_dataset.csv"
        )

    def load_aqi_dataset(self) -> pd.DataFrame:
        return pd.read_csv(
            self.processed_path / "aqi_dataset.csv"
        )

    def get_climate_overview(self) -> dict:
        climate = self.load_climate_data()

        return {
            "records": int(len(climate)),
            "avg_temperature": round(
                climate["temperature"].mean(), 2
            )
            if "temperature" in climate.columns
            else 0,
            "avg_humidity": round(
                climate["humidity"].mean(), 2
            )
            if "humidity" in climate.columns
            else 0,
            "avg_rainfall": round(
                climate["rainfall"].mean(), 2
            )
            if "rainfall" in climate.columns
            else 0,
        }


dataset_manager = DatasetManager()