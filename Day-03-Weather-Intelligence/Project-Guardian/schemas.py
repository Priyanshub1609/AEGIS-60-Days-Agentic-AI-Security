
from pydantic import BaseModel, Field
from typing import Literal, Optional


class UserMessage(BaseModel):
    session_id: str
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)


class SecurityResult(BaseModel):
    allowed: bool
    risk: Literal["LOW", "MEDIUM", "HIGH"]
    reason: str


class WeatherResult(BaseModel):
    city: str
    temperature: float
    humidity: float
    wind_speed: float


class GuardianResponse(BaseModel):
    message: str
    route: Literal["general", "weather"]
    security: SecurityResult
    weather: Optional[WeatherResult] = None
