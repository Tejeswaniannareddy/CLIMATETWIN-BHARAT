import pandas as pd
import numpy as np


class DataCleaningService:
    def __init__(self):
        pass

    def remove_duplicates(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        return dataframe.drop_duplicates()

    def fill_missing_values(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        numeric_columns = df.select_dtypes(
            include=[np.number]
        ).columns

        categorical_columns = df.select_dtypes(
            exclude=[np.number]
        ).columns

        for column in numeric_columns:
            df[column] = df[column].fillna(
                df[column].median()
            )

        for column in categorical_columns:
            mode_value = (
                df[column].mode()[0]
                if not df[column].mode().empty
                else "Unknown"
            )

            df[column] = df[column].fillna(
                mode_value
            )

        return df

    def remove_outliers(
        self,
        dataframe: pd.DataFrame,
        threshold: float = 1.5
    ) -> pd.DataFrame:
        df = dataframe.copy()

        numeric_columns = df.select_dtypes(
            include=[np.number]
        ).columns

        for column in numeric_columns:
            q1 = df[column].quantile(0.25)
            q3 = df[column].quantile(0.75)

            iqr = q3 - q1

            lower_bound = q1 - threshold * iqr
            upper_bound = q3 + threshold * iqr

            df = df[
                (df[column] >= lower_bound)
                & (df[column] <= upper_bound)
            ]

        return df

    def standardize_column_names(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = dataframe.copy()

        df.columns = [
            col.strip()
            .lower()
            .replace(" ", "_")
            for col in df.columns
        ]

        return df

    def clean_dataset(
        self,
        dataframe: pd.DataFrame
    ) -> pd.DataFrame:
        df = self.standardize_column_names(
            dataframe
        )

        df = self.remove_duplicates(df)

        df = self.fill_missing_values(df)

        return df.reset_index(drop=True)

    def data_quality_report(
        self,
        dataframe: pd.DataFrame
    ) -> dict:
        return {
            "rows": int(dataframe.shape[0]),
            "columns": int(dataframe.shape[1]),
            "missing_values": int(
                dataframe.isnull().sum().sum()
            ),
            "duplicate_rows": int(
                dataframe.duplicated().sum()
            )
        }