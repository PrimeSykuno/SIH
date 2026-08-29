from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Alert


router = APIRouter(
    prefix="/api/v1/alerts",
    tags=["Alerts"]
)


@router.get("/")
def get_alerts(
    db: Session = Depends(get_db)
):

    alerts = (
        db.query(Alert)
        .order_by(
            Alert.created_at.desc()
        )
        .limit(100)
        .all()
    )

    return [
        {
            "id": alert.id,

            "risk_zone_id":
                alert.risk_zone_id,

            "level":
                alert.alert_level,

            "message":
                alert.message,

            "acknowledged":
                alert.acknowledged,

            "created_at":
                alert.created_at
        }

        for alert in alerts
    ]
