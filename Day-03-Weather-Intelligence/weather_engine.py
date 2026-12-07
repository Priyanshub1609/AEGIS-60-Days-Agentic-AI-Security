
import requests


class WeatherEngine:

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

    def get_coordinates(self, city):

        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        try:
            response = requests.get(
                self.GEOCODING_URL,
                params=params,
                timeout=10
            )
            response.raise_for_status()

            data = response.json()
            results = data.get("results", [])

            if not results:
                raise ValueError(f"City not found: {city}")

            location = results[0]

            return {
                "name": location["name"],
                "country": location.get("country", "Unknown"),
                "latitude": location["latitude"],
                "longitude": location["longitude"]
            }

        except requests.RequestException as error:
            raise RuntimeError(f"Geocoding API error: {error}") from error

    def get_weather(self, city):

        location = self.get_coordinates(city)

        params = {
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "precipitation",
                "weather_code",
                "wind_speed_10m"
            ],
            "timezone": "auto"
        }

        try:
            response = requests.get(
                self.WEATHER_URL,
                params=params,
                timeout=10
            )
            response.raise_for_status()

            data = response.json()
            current = data["current"]

            return {
                "city": location["name"],
                "country": location["country"],
                "temperature": current["temperature_2m"],
                "feels_like": current["apparent_temperature"],
                "humidity": current["relative_humidity_2m"],
                "precipitation": current["precipitation"],
                "weather_code": current["weather_code"],
                "wind_speed": current["wind_speed_10m"],
                "time": current["time"]
            }

        except (requests.RequestException, KeyError) as error:
            raise RuntimeError(f"Weather API error: {error}") from error
