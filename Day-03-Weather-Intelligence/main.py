
from weather_engine import WeatherEngine

weather = WeatherEngine()

try:
    result = weather.get_weather("Delhi")

    print("\n========== AEGIS WEATHER REPORT ==========")
    print(f"City: {result['city']}, {result['country']}")
    print(f"Temperature: {result['temperature']}°C")
    print(f"Feels Like: {result['feels_like']}°C")
    print(f"Humidity: {result['humidity']}%")
    print(f"Precipitation: {result['precipitation']} mm")
    print(f"Wind Speed: {result['wind_speed']} km/h")
    print(f"Weather Code: {result['weather_code']}")
    print(f"Updated: {result['time']}")
    print("==========================================")

except (RuntimeError, ValueError) as error:
    print(f"AEGIS Error: {error}")

from config import APP_NAME, VERSION, DEFAULT_CITY
from weather_engine import WeatherEngine
from intelligence import WeatherIntelligence


def main():

    print("\n" + "=" * 50)
    print(f" {APP_NAME}")
    print(f" Version: {VERSION}")
    print("=" * 50)

    city = input(
        f"\nEnter city name (default: {DEFAULT_CITY}): "
    ).strip()

    if not city:
        city = DEFAULT_CITY

    weather_engine = WeatherEngine()
    intelligence = WeatherIntelligence()

    try:

        weather = weather_engine.get_weather(city)

        report = intelligence.generate_report(weather)

        print("\n========== WEATHER INTELLIGENCE ==========")

        print(f"Location: {weather['city']}, {weather['country']}")
        print(f"Condition: {report['condition']}")
        print(f"Temperature: {report['temperature']}°C")
        print(f"Feels Like: {report['feels_like']}°C")
        print(f"Humidity: {report['humidity']}%")
        print(f"Wind Speed: {report['wind_speed']} km/h")

        print("\n========== AEGIS RECOMMENDATIONS ==========")

        for number, recommendation in enumerate(
            report["recommendations"], start=1
        ):
            print(f"{number}. {recommendation}")

        print("\n===========================================")

    except (RuntimeError, ValueError) as error:
        print(f"\nAEGIS Error: {error}")


if __name__ == "__main__":
    main()
