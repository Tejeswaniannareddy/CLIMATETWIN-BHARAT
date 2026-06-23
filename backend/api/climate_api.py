from fastapi import APIRouter

from backend.datasets import dataset_manager
from backend.services.climate_twin_engine import ClimateTwinEngine

router = APIRouter()

twin_engine = ClimateTwinEngine()


@router.get("/overview")
def climate_overview():
    overview = dataset_manager.get_climate_overview()

    twin_state = twin_engine.generate_twin_snapshot()

    return {
        "success": True,
        "overview": overview,
        "digital_twin": twin_state
    }


@router.get("/twin")
def climate_twin():
    return {
        "success": True,
        "data": twin_engine.generate_twin_snapshot()
    }


@router.get("/risk-score")
def climate_risk_score():
    twin = twin_engine.generate_twin_snapshot()

    score = twin_engine.calculate_climate_risk(
        twin["temperature"],
        twin["humidity"],
        twin["rainfall"],
        twin["aqi"]
    )

    return {
        "success": True,
        "risk_score": score,
        "risk_category": twin_engine.risk_category(score)
    }