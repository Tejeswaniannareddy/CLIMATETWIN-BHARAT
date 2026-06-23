import PredictionForm from "../components/PredictionForm";
import PredictionResult from "../components/PredictionResult";

function WildfirePage() {
  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Wildfire Risk Prediction</h1>
        <p>
          Assess wildfire probability using
          temperature, humidity, wind patterns,
          vegetation dryness, and climate indicators.
        </p>
      </div>

      <PredictionForm riskType="wildfire" />

      <PredictionResult riskType="wildfire" />
    </div>
  );
}

export default WildfirePage;
