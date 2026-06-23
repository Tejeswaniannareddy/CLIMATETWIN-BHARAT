import PredictionForm from "../components/PredictionForm";
import PredictionResult from "../components/PredictionResult";

function AQIPage() {
  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Air Quality Risk Prediction</h1>
        <p>
          Monitor air pollution trends and predict
          AQI-related health risks using climate,
          emissions, and environmental indicators.
        </p>
      </div>

      <PredictionForm riskType="aqi" />

      <PredictionResult riskType="aqi" />
    </div>
  );
}

export default AQIPage;