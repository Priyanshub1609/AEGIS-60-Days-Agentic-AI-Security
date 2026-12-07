class RequestRouter:

    def route(self, message):
        message = message.lower().strip()

        weather_keywords = [
            "weather", "temperature", "humidity",
            "forecast", "wind"
        ]

        for keyword in weather_keywords:
            if keyword in message:
                return "weather"

        return "general"