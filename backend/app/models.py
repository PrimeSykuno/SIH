from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Text,
    DateTime,
    Boolean
)

from datetime import datetime

from .database import Base


class RiskZone(Base):
    __tablename__ = "risk_zones"

    id = Column(Integer, primary_key=True, index=True)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    rainfall_1h = Column(Float, default=0)
    rainfall_24h = Column(Float, default=0)
    rainfall_7d = Column(Float, default=0)

    soil_moisture = Column(Float, default=0)

    slope = Column(Float, default=0)
    elevation = Column(Float, default=0)

    historical_events = Column(
        Integer,
        default=0
    )

    ndvi_change = Column(
        Float,
        default=0
    )

    risk_score = Column(Float, default=0)

    risk_level = Column(
        String(20),
        default="LOW"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


class FieldReport(Base):
    __tablename__ = "field_reports"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    latitude = Column(
        Float,
        nullable=False
    )

    longitude = Column(
        Float,
        nullable=False
    )

    report_type = Column(
        String(50),
        nullable=False
    )

    severity = Column(
        String(20),
        nullable=False
    )

    description = Column(
        Text,
        nullable=True
    )

    image_url = Column(
        String(500),
        nullable=True
    )

    synced = Column(
        Boolean,
        default=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    risk_zone_id = Column(
        Integer,
        nullable=True
    )

    alert_level = Column(
        String(20),
        nullable=False
    )

    message = Column(
        Text,
        nullable=False
    )

    acknowledged = Column(
        Boolean,
        default=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
