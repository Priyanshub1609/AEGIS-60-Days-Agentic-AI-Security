
from schemas import (
    UserMessage,
    SecurityResult,
    WeatherResult,
    GuardianResponse
)

user = UserMessage(
    session_id="test-session",
    role="user",
    content="Hello Guardian"
)

security = SecurityResult(
    allowed=True,
    risk="LOW",
    reason="Safe request"
)

weather = WeatherResult(
    city="Delhi",
    temperature=25.0,
    humidity=60.0,
    wind_speed=12.5
)

response = GuardianResponse(
    message="Weather retrieved successfully",
    route="weather",
    security=security,
    weather=weather
)

print(user.model_dump())
print(response.model_dump())

print("ALL SCHEMA TESTS PASSED")
