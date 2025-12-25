
from weather_app.weather_api import WeatherAPI
from weather_app.weather_parser import parse_weather
from weather_app.weather_display import display

api = WeatherAPI()

while True:
    city = input("\nEnter city name (or quit): ")
    if city.lower() == "quit":
        break

    data = api.get_current_weather(city)
    if data:
        display(parse_weather(data))
    else:
        print("Unable to fetch weather. Check city name or API key.")
