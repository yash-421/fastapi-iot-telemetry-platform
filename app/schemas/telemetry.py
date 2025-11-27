from pydantic import BaseModel, Field
from datetime import datetime

class TelemetryIn(BaseModel):
    vehicle_id: int
    speed: float
    fuel_level: float
    engine_temp: float
    lat: float
    lng: float
    ts: datetime = Field(default_factory=datetime.utcnow)

