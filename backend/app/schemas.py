from pydantic import BaseModel, Field
from typing import Optional


class RiskInput(BaseModel):

    latitude: float = Field(
        ...,
        ge=-90,
        le=90
    )

    longitude: float = Field(
        ...,
        ge=-180,
        le=180
    )

    rainfall_1h: float = Field(
        0,
        ge=0
    )

    rainfall_24h: float = Field(
        0,
        ge=0
    )

    rainfall_7d: float = Field(
        0,
        ge=0
    )

    soil_moisture: float = Field(
        0,
        ge=0,
        le=1
    )

    slope: float = Field(
        0,
        ge=0,
        le=90
    )

    elevation: float = Field(
        0,
        ge=-500,
        le=10000
    )

    historical_events: int = Field(
        0,
        ge=0
    )

    ndvi_change: float = Field(
        0,
        ge=-1,
        le=1
    )


class FieldReportCreate(BaseModel):

    latitude: float

    longitude: float

    report_type: str

    severity: str

    description: Optional[str] = None

    image_url: Optional[str] = None
