from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.report_generator import ReportGenerator

router = APIRouter()

report_generator = ReportGenerator()


class ReportRequest(BaseModel):
    report_type: str
    location: str
    risk_score: float
    risk_category: str
    summary: str


@router.post("/generate")
def generate_report(payload: ReportRequest):
    file_path = report_generator.generate_pdf(
        report_type=payload.report_type,
        location=payload.location,
        risk_score=payload.risk_score,
        risk_category=payload.risk_category,
        summary=payload.summary
    )

    return {
        "success": True,
        "report_path": file_path
    }


@router.get("/types")
def report_types():
    return {
        "supported_reports": [
            "flood",
            "drought",
            "heatwave",
            "aqi"
        ]
    }