from pathlib import Path
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Settings(BaseSettings):
    app_name: str = Field(default="ClimateTwin-Bharat")
    api_version: str = Field(default="v1")

    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8000)

    debug: bool = Field(default=True)

    database_url: str = Field(
        default="sqlite:///./climate_twin.db"
    )

    model_dir: str = Field(default="backend/models")

    flood_model: str = Field(
        default="backend/models/flood_model.pkl"
    )

    drought_model: str = Field(
        default="backend/models/drought_model.pkl"
    )

    heatwave_model: str = Field(
        default="backend/models/heatwave_model.pkl"
    )

    aqi_model: str = Field(
        default="backend/models/aqi_model.pkl"
    )

    raw_data_path: str = Field(default="data/raw")

    processed_data_path: str = Field(
        default="data/processed"
    )

    reports_path: str = Field(default="data/reports")

    allowed_origins: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
    ]

    default_risk_threshold: int = 50

    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()