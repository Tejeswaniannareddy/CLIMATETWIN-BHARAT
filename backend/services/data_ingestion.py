from pathlib import Path

import pandas as pd

from backend.config import settings


class DataIngestionService:
    def __init__(self):
        self.raw_path = Path(settings.raw_data_path)

    def read_csv(self, filename: str) -> pd.DataFrame:
        file_path = self.raw_path / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        return pd.read_csv(file_path)

    def load_climate_data(self) -> pd.DataFrame:
        return self.read_csv("climate_data.csv")

    def load_rainfall_data(self) -> pd.DataFrame:
        return self.read_csv("rainfall_data.csv")

    def load_aqi_data(self) -> pd.DataFrame:
        return self.read_csv("aqi_data.csv")

    def load_satellite_data(self) -> pd.DataFrame:
        return self.read_csv("satellite_data.csv")

    def merge_datasets(self) -> pd.DataFrame:
        climate = self.load_climate_data()
        rainfall = self.load_rainfall_data()

        common_columns = [
            col for col in ["district", "date"]
            if col in climate.columns and col in rainfall.columns
        ]

        if not common_columns:
            return climate

        merged = climate.merge(
            rainfall,
            on=common_columns,
            how="left"
        )

        return merged

    def dataset_summary(self) -> dict:
        climate = self.load_climate_data()

        return {
            "rows": int(climate.shape[0]),
            "columns": int(climate.shape[1]),
            "features": climate.columns.tolist()
        }