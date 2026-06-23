from datetime import datetime


def calculate_risk_score(
    value: float,
    minimum: float = 0.0,
    maximum: float = 100.0
) -> float:
    """
    Convert any numeric value into a bounded
    climate risk score between 0 and 100.
    """

    if maximum <= minimum:
        return 0.0

    score = (
        (value - minimum)
        / (maximum - minimum)
    ) * 100

    return round(
        max(0.0, min(100.0, score)),
        2
    )


def normalize_value(
    value: float,
    source_min: float,
    source_max: float
) -> float:
    """
    Min-max normalization.
    """

    if source_max == source_min:
        return 0.0

    return round(
        (value - source_min)
        / (source_max - source_min),
        6
    )


def current_timestamp() -> str:
    """
    Current UTC timestamp.
    """

    return datetime.utcnow().isoformat()


def percentage_change(
    old_value: float,
    new_value: float
) -> float:
    if old_value == 0:
        return 0.0

    return round(
        ((new_value - old_value) / old_value) * 100,
        2
    )


def risk_category(score: float) -> str:
    if score >= 80:
        return "Critical"

    if score >= 60:
        return "High"

    if score >= 40:
        return "Moderate"

    return "Low"


def safe_float(value, default=0.0) -> float:
    try:
        return float(value)
    except Exception:
        return float(default)


def build_prediction_response(
    risk_type: str,
    score: float,
    metadata: dict | None = None
) -> dict:

    return {
        "risk_type": risk_type,
        "risk_score": round(score, 2),
        "risk_level": risk_category(score),
        "timestamp": current_timestamp(),
        "metadata": metadata or {}
    }