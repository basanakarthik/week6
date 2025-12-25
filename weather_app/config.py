
import os
from pathlib import Path
from dotenv import load_dotenv

# Force load .env from project root
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"

if not API_KEY:
    raise RuntimeError("Missing WEATHER_API_KEY. Create .env in project root.")
