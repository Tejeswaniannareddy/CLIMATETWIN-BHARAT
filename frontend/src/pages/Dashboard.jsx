import ClimateOverview from "../components/ClimateOverview";
import RiskCards from "../components/RiskCards";
import ClimateMap from "../components/ClimateMap";
import PredictionCharts from "../components/PredictionCharts";

function Dashboard() {
  return (
    <div className="dashboard-page">
      <div className="page-header">
        <h1>ClimateTwin-Bharat Dashboard</h1>
        <p>
          AI-powered climate digital twin for monitoring,
          prediction, and risk assessment.
        </p>
      </div>

      <ClimateOverview />

      <RiskCards />

      <div className="dashboard-grid">
        <ClimateMap />
        <PredictionCharts />
      </div>
    </div>
  );
}

export default Dashboard;