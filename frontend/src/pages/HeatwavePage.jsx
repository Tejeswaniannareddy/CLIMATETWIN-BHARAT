import PredictionForm from "../components/PredictionForm";
import PredictionResult from "../components/PredictionResult";

function HeatwavePage() {
  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Heatwave Risk Prediction</h1>
        <p>
          Analyze extreme temperature events and
          heat stress risks using climate and
          environmental parameters.
        </p>
      </div>

      <PredictionForm riskType="heatwave" />

      <PredictionResult riskType="heatwave" />
    </div>
  );
}

export default HeatwavePage;