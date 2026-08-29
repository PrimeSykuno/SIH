from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routes import risk, reports, alerts


app = FastAPI(
    title="LandslideGuard AI",
    description=(
        "AI-powered landslide early warning "
        "and risk monitoring system"
    ),
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


Base.metadata.create_all(bind=engine)


app.include_router(risk.router)
app.include_router(reports.router)
app.include_router(alerts.router)


@app.get("/")
def root():
    return {
        "application": "LandslideGuard AI",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }