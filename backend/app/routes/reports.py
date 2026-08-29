from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from ..database import get_db
from ..models import FieldReport
from ..schemas import FieldReportCreate


router = APIRouter(
    prefix="/api/v1/reports",
    tags=["Field Reports"]
)


@router.post("/")
def create_report(
    report: FieldReportCreate,
    db: Session = Depends(get_db)
):

    db_report = FieldReport(
        latitude=report.latitude,
        longitude=report.longitude,
        report_type=report.report_type,
        severity=report.severity,
        description=report.description,
        image_url=report.image_url
    )

    db.add(
        db_report
    )

    db.commit()

    db.refresh(
        db_report
    )

    return {
        "id": db_report.id,
        "message":
            "Field report submitted successfully",
        "report": {
            "latitude":
                db_report.latitude,

            "longitude":
                db_report.longitude,

            "type":
                db_report.report_type,

            "severity":
                db_report.severity
        }
    }


@router.get("/")
def get_reports(
    db: Session = Depends(get_db)
):

    reports = (
        db.query(FieldReport)
        .order_by(
            FieldReport.created_at.desc()
        )
        .limit(500)
        .all()
    )

    return [
        {
            "id": report.id,

            "latitude":
                report.latitude,

            "longitude":
                report.longitude,

            "type":
                report.report_type,

            "severity":
                report.severity,

            "description":
                report.description,

            "image_url":
                report.image_url,

            "created_at":
                report.created_at
        }

        for report in reports
    ]
