from fastapi import FastAPI
from app.api.v1.telemetry import router as telemetry_router
from app.db import session  # Ensure database session is initialized
app = FastAPI(
    title="IOT Telemetry Platform",
)


app.include_router(telemetry_router, prefix="/api/v1/telemetry")


@app.get("/")
def root():
    return {"status": "ok", "message": "IoT Telemetry Backend Running"}


