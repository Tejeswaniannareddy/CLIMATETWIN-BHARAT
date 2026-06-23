import ReportsList from "../components/ReportsList";
import ReportGenerator from "../components/ReportGenerator";

function ReportsPage() {
  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Climate Reports</h1>
        <p>
          Generate, download, and review climate
          risk assessment reports across regions.
        </p>
      </div>

      <ReportGenerator />

      <ReportsList />
    </div>
  );
}

export default ReportsPage;