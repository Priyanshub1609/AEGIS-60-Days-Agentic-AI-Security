from weather_engine import GuardianWeather

weather = GuardianWeather()

result = weather.get_weather("Delhi")

print("===== GUARDIAN WEATHER =====")
print(result)