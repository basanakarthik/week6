
import requests, json, time
from pathlib import Path
from .config import API_KEY, BASE_URL

CACHE_DIR = Path("data/cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)
CACHE_TIME = 600

class WeatherAPI:
    def get_current_weather(self, city):
        city = city.strip()
        cache = CACHE_DIR / f"{city.lower()}.json"

        if cache.exists() and time.time() - cache.stat().st_mtime < CACHE_TIME:
            return json.load(open(cache))

        params = {"q": city, "appid": API_KEY, "units": "metric"}

        try:
            res = requests.get(f"{BASE_URL}/weather", params=params, timeout=10)
            if res.status_code == 200:
                data = res.json()
                json.dump(data, open(cache,"w"), indent=2)
                return data
            elif res.status_code == 401:
                print("Invalid API key")
            elif res.status_code == 404:
                print("City not found")
            else:
                print("API error:", res.status_code)
        except requests.exceptions.RequestException as e:
            print("Network error:", e)

        return None
