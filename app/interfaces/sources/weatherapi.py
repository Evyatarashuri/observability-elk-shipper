# app/interfaces/sources/weatherapi.py
import requests
from typing import List
from app.domain.weather import WeatherLog

class WeatherAPISource:
    BASE_URL = "http://api.weatherapi.com/v1/current.json"

    def __init__(self, *, cities: List[str], api_key: str):
        self.cities = cities
        self.api_key = api_key

    def fetch(self) -> List[WeatherLog]:
        results: List[WeatherLog] = []
        for city in self.cities:
            resp = requests.get(
                self.BASE_URL,
                params={"key": self.api_key, "q": city},
                timeout=10,
            )
            data = resp.json()
            results.append(
                WeatherLog(
                    city=city,
                    temperature_celsius=float(data["current"]["temp_c"]),
                    description=data["current"]["condition"]["text"],
                    source_provider="weatherapi",
                )
            )
        return results
