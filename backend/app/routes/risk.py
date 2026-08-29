from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import RiskZone
from ..schemas import RiskInput
from ..ml.predictor import RiskPredictor


router = APIRouter(
    prefix="/api/v1/risk",
    tags=["Risk"]
)

predictor = RiskPredictor()


@router.post("/predict")
def predict_risk(
    request: RiskInput,
    db: Session = Depends(get_db)
):
    data = request.model_dump()

    try:
        # Run ML prediction
        result = predictor.predict(data)

        # Create database record
        risk_zone = RiskZone(
            latitude=data["latitude"],
            longitude=data["longitude"],

            rainfall_1h=data["rainfall_1h"],
            rainfall_24h=data["rainfall_24h"],
            rainfall_7d=data["rainfall_7d"],

            soil_moisture=data["soil_moisture"],

            slope=data["slope"],
            elevation=data["elevation"],

            historical_events=data["historical_events"],
            ndvi_change=data["ndvi_change"],

            risk_score=result["risk_score"],
            risk_level=result["risk_level"]
        )

        db.add(risk_zone)
        db.commit()
        db.refresh(risk_zone)

        return {
            "id": risk_zone.id,
            "location": {
                "latitude": data["latitude"],
                "longitude": data["longitude"]
            },
            **result
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Risk prediction failed: {str(e)}"
        )


@router.get("/zones")
def get_risk_zones(
    db: Session = Depends(get_db)
):
    zones = (
        db.query(RiskZone)
        .order_by(RiskZone.updated_at.desc())
        .limit(500)
        .all()
    )

    return [
        {
            "id": zone.id,
            "latitude": zone.latitude,
            "longitude": zone.longitude,
            "risk_score": zone.risk_score,
            "risk_level": zone.risk_level,
            "updated_at": zone.updated_at
        }
        for zone in zones
    ]