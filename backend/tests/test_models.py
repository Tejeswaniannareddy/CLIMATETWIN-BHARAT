from backend.ml.prediction_pipeline import PredictionPipeline


def test_prediction_pipeline_initialization():
    pipeline = PredictionPipeline()

    assert pipeline is not None
    assert isinstance(pipeline.models, dict)


def test_risk_level_low():
    assert (
        PredictionPipeline.risk_level(20)
        == "Low"
    )


def test_risk_level_moderate():
    assert (
        PredictionPipeline.risk_level(50)
        == "Moderate"
    )


def test_risk_level_high():
    assert (
        PredictionPipeline.risk_level(70)
        == "High"
    )


def test_risk_level_critical():
    assert (
        PredictionPipeline.risk_level(90)
        == "Critical"
    )


def test_prepare_input():
    payload = {
        "temperature": 35,
        "rainfall": 100,
        "humidity": 80
    }

    df = PredictionPipeline._prepare_input(
        payload
    )

    assert df.shape[0] == 1
    assert "temperature" in df.columns
    assert "rainfall" in df.columns
    assert "humidity" in df.columns


def test_invalid_model_prediction():
    pipeline = PredictionPipeline()

    try:
        pipeline.predict(
            "invalid_model",
            {"temperature": 30}
        )
    except ValueError:
        assert True
        return

    assert False