from typing import Dict, List


REQUIRED_PREDICTION_FIELDS = [
    "temperature",
    "rainfall",
    "humidity"
]


def validate_prediction_payload(
    payload: Dict
) -> Dict:
    """
    Validate incoming prediction payload.
    """

    if not isinstance(payload, dict):
        raise ValueError(
            "Payload must be a JSON object."
        )

    missing_fields: List[str] = [
        field
        for field in REQUIRED_PREDICTION_FIELDS
        if field not in payload
    ]

    if missing_fields:
        raise ValueError(
            f"Missing required fields: "
            f"{', '.join(missing_fields)}"
        )

    validated = {}

    for key, value in payload.items():
        try:
            validated[key] = float(value)
        except (TypeError, ValueError):
            validated[key] = value

    return validated


def validate_coordinates(
    latitude: float,
    longitude: float
) -> bool:
    return (
        -90 <= latitude <= 90
        and
        -180 <= longitude <= 180
    )


def validate_risk_score(
    score: float
) -> bool:
    return 0 <= score <= 100


def validate_location(
    location: str
) -> bool:
    return (
        isinstance(location, str)
        and len(location.strip()) > 0
    )


def validate_report_request(
    payload: Dict
) -> Dict:

    required = [
        "report_type",
        "location",
        "risk_score"
    ]

    missing = [
        field
        for field in required
        if field not in payload
    ]

    if missing:
        raise ValueError(
            f"Missing fields: {', '.join(missing)}"
        )

    return payload