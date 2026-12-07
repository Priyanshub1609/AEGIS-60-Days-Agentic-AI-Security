
class WeatherIntelligence:

    @staticmethod
    def describe_weather(code):

        weather_conditions = {
            0: "Clear Sky",
            1: "Mainly Clear",
            2: "Partly Cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing Rime Fog",
            51: "Light Drizzle",
            53: "Moderate Drizzle",
            55: "Heavy Drizzle",
            61: "Slight Rain",
            63: "Moderate Rain",
            65: "Heavy Rain",
            71: "Slight Snow",
            73: "Moderate Snow",
            75: "Heavy Snow",
            80: "Rain Showers",
            81: "Moderate Rain Showers",
            82: "Violent Rain Showers",
            95: "Thunderstorm",
            96: "Thunderstorm with Hail",
            99: "Severe Thunderstorm with Hail"
        }

        return weather_conditions.get(code, "Unknown Conditions")

    def generate_report(self, weather):

        temperature = weather["temperature"]
        feels_like = weather["feels_like"]
        humidity = weather["humidity"]
        precipitation = weather["precipitation"]
        wind_speed = weather["wind_speed"]
        code = weather["weather_code"]

        condition = self.describe_weather(code)

        recommendations = []

        # Temperature analysis
        if feels_like <= 10:
            recommendations.append(
                "Wear warm clothes. It feels cold outside."
            )
        elif feels_like >= 35:
            recommendations.append(
                "Stay hydrated and avoid prolonged outdoor activity."
            )
        elif feels_like >= 30:
            recommendations.append(
                "Carry water and avoid excessive sun exposure."
            )
        else:
            recommendations.append(
                "Temperature is relatively comfortable."
            )

        # Rain analysis
        if precipitation > 0:
            recommendations.append(
                "Rain is currently being recorded. Consider carrying an umbrella."
            )
        elif code in [51, 53, 55, 61, 63, 65, 80, 81, 82]:
            recommendations.append(
                "Rain-related weather conditions are reported. Carry an umbrella."
            )

        # Humidity analysis
        if humidity >= 80:
            recommendations.append(
                "Humidity is high. Wear breathable clothing."
            )
        elif humidity <= 30:
            recommendations.append(
                "Humidity is low. Stay hydrated."
            )

        # Wind analysis
        if wind_speed >= 40:
            recommendations.append(
                "Strong winds detected. Be careful outdoors."
            )

        # Weather condition analysis
        if code in [95, 96, 99]:
            recommendations.append(
                "Thunderstorm conditions reported. Seek safe shelter."
            )
        elif code in [45, 48]:
            recommendations.append(
                "Fog reported. Take extra care while travelling."
            )

        return {
            "condition": condition,
            "temperature": temperature,
            "feels_like": feels_like,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "recommendations": recommendations
        }
