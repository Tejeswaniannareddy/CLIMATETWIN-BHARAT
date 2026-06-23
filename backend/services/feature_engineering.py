import pandas as pd
import numpy as np


class FeatureEngineeringService:
    def __init__(self):
        pass

    def add_rainfall_intensity(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        if "rainfall" in df.columns:
            df["rainfall_intensity"] = (
                df["rainfall"] / 24.0
            )

        return df

    def add_heat_index(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        if (
            "temperature" in df.columns
            and "humidity" in df.columns
        ):
            df["heat_index"] = (
                df["temperature"]
                + (0.1 * df["humidity"])
            )

        return df

    def add_drought_index(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        required = {
            "rainfall",
            "temperature",
            "soil_moisture"
        }

        if required.issubset(df.columns):
            df["drought_index"] = (
                (100 - df["soil_moisture"])
                + df["temperature"]
                - (0.3 * df["rainfall"])
            )

        return df

    def add_flood_index(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        required = {
            "rainfall",
            "river_level",
            "soil_moisture"
        }

        if required.issubset(df.columns):
            df["flood_index"] = (
                (0.4 * df["rainfall"])
                + (5 * df["river_level"])
                + (0.3 * df["soil_moisture"])
            )

        return df

    def add_aqi_index(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        required = {
            "pm25",
            "pm10",
            "no2",
            "so2"
        }

        if required.issubset(df.columns):
            df["aqi_index"] = (
                (0.4 * df["pm25"])
                + (0.3 * df["pm10"])
                + (0.2 * df["no2"])
                + (0.1 * df["so2"])
            )

        return df

    def engineer_features(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        df = self.add_rainfall_intensity(df)
        df = self.add_heat_index(df)
        df = self.add_drought_index(df)
        df = self.add_flood_index(df)
        df = self.add_aqi_index(df)

        df.replace(
            [np.inf, -np.inf],
            np.nan,
            inplace=True
        )

        df.fillna(0, inplace=True)

        return df