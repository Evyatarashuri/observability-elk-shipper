# app/interfaces/sources/openweathermap.py
import requests
from typing import List
from app.domain.weather import WeatherLog

class OpenWeatherMapSource:
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, *, cities: List[str], api_key: str):
        self.cities = cities
        self.api_key = api_key

    def fetch(self) -> List[WeatherLog]:
        results: List[WeatherLog] = []
        for city in self.cities:
            resp = requests.get(
                self.BASE_URL,
                params={"q": city, "appid": self.api_key, "units": "metric"},
                timeout=10,
            )
            data = resp.json()
            results.append(
                WeatherLog(
                    city=city,
                    temperature_celsius=float(data["main"]["temp"]),
                    description=data["weather"][0]["description"],
                    source_provider="openweathermap",
                )
            )
        return results
