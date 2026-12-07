
import requests


class GuardianWeather:

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

    def get_coordinates(self, city):

        response = requests.get(
            self.GEOCODING_URL,
            params={"name": city, "count": 1},
            timeout=10
        )

        response.raise_for_status()
        results = response.json().get("results", [])

        if not results:
            raise ValueError("City not found.")

        return results[0]["latitude"], results[0]["longitude"]

    def get_weather(self, city):

        latitude, longitude = self.get_coordinates(city)

        response = requests.get(
            self.WEATHER_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "timezone": "auto"
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()["current"]

        return {
            "city": city,
            "temperature": data["temperature_2m"],
            "humidity": data["relative_humidity_2m"],
            "wind_speed": data["wind_speed_10m"]
        }
