import PredictionForm from "../components/PredictionForm";
import PredictionResult from "../components/PredictionResult";

function FloodPage() {
  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Flood Risk Prediction</h1>
        <p>
          Predict flood risk using climate, rainfall,
          and environmental indicators.
        </p>
      </div>

      <PredictionForm riskType="flood" />

      <PredictionResult riskType="flood" />
    </div>
  );
}

export default FloodPage;