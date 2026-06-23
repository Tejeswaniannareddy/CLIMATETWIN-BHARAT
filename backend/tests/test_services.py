from backend.services.climate_twin_engine import ClimateTwinEngine
from backend.services.recommendation_engine import RecommendationEngine
from backend.services.notification_service import NotificationService


def test_climate_twin_engine():
    engine = ClimateTwinEngine()

    payload = {
        "temperature": 36,
        "rainfall": 120,
        "humidity": 70,
        "aqi": 95
    }

    result = engine.compute(payload)

    assert isinstance(result, dict)
    assert "overall_risk" in result


def test_flood_recommendations():
    engine = RecommendationEngine()

    recommendations = engine.flood_recommendations(85)

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_drought_recommendations():
    engine = RecommendationEngine()

    recommendations = engine.drought_recommendations(75)

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_heatwave_recommendations():
    engine = RecommendationEngine()

    recommendations = engine.heatwave_recommendations(80)

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_aqi_recommendations():
    engine = RecommendationEngine()

    recommendations = engine.aqi_recommendations(90)

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_notification_creation():
    service = NotificationService()

    notification = service.create_notification(
        title="Test Alert",
        message="Testing notification service",
        severity="info"
    )

    assert "id" in notification
    assert notification["title"] == "Test Alert"


def test_risk_alert_creation():
    service = NotificationService()

    alert = service.create_risk_alert(
        risk_type="flood",
        location="Mumbai",
        risk_score=88
    )

    assert alert["severity"] == "critical"