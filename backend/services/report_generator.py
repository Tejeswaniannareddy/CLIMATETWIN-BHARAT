from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


class ReportGenerator:
    def __init__(self, reports_root: str = "data/reports"):
        self.reports_root = Path(reports_root)
        self.reports_root.mkdir(parents=True, exist_ok=True)

    def generate_report(
        self,
        report_type: str,
        location: str,
        risk_score: float,
        prediction: str,
        recommendations: list[str]
    ) -> str:

        report_dir = self.reports_root / f"{report_type}_reports"
        report_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{location.replace(' ', '_')}_{timestamp}.pdf"
        filepath = report_dir / filename

        pdf = canvas.Canvas(str(filepath), pagesize=A4)

        pdf.setTitle(f"{report_type.title()} Risk Report")

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(50, 800, "ClimateTwin-Bharat")

        pdf.setFont("Helvetica", 12)
        pdf.drawString(50, 770, f"Generated: {datetime.now()}")
        pdf.drawString(50, 745, f"Location: {location}")
        pdf.drawString(50, 720, f"Risk Type: {report_type.title()}")
        pdf.drawString(50, 695, f"Risk Score: {round(risk_score, 2)}")
        pdf.drawString(50, 670, f"Prediction: {prediction}")

        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(50, 630, "Recommendations")

        pdf.setFont("Helvetica", 12)

        y = 605
        for item in recommendations:
            pdf.drawString(60, y, f"• {item}")
            y -= 25

        pdf.save()

        return str(filepath)

    def generate_summary_report(self, summary: dict) -> str:
        report_dir = self.reports_root
        report_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = report_dir / f"climate_summary_{timestamp}.pdf"

        pdf = canvas.Canvas(str(filepath), pagesize=A4)

        pdf.setTitle("Climate Summary Report")

        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(50, 800, "ClimateTwin-Bharat Summary Report")

        y = 760

        pdf.setFont("Helvetica", 12)

        for key, value in summary.items():
            pdf.drawString(50, y, f"{key}: {value}")
            y -= 25

        pdf.save()

        return str(filepath)