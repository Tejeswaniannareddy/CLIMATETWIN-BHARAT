import PredictionForm from "../components/PredictionForm";
import PredictionResult from "../components/PredictionResult";

function DroughtPage() {
  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Drought Risk Prediction</h1>
        <p>
          Estimate drought vulnerability using
          weather patterns, soil conditions,
          and environmental parameters.
        </p>
      </div>

      <PredictionForm riskType="drought" />

      <PredictionResult riskType="drought" />
    </div>
  );
}

export default DroughtPage;