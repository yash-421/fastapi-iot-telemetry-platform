from fastapi import APIRouter
from app.schemas.telemetry import TelemetryIn

router = APIRouter()

@router.post("/ingest")
def ingest_telemetry(payload: TelemetryIn):
    return {"received": True, "data": payload}
