
def display(w):
    print("\n🌤️ WEATHER DASHBOARD")
    print("====================")
    print(f"City: {w['city']}")
    print(f"Temperature: {w['temp']}°C")
    print(f"Humidity: {w['humidity']}%")
    print(f"Wind Speed: {w['wind']} m/s")
    print(f"Condition: {w['condition']}")
