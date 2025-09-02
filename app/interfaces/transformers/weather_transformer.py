from typing import Dict
from app.domain.weather import WeatherLog

def from_csv_row(row: Dict) -> WeatherLog:
    return WeatherLog(
        city=row["city"],
        temperature_celsius=float(row["temperature"]),
        description=row["description"],
        source_provider="file"
    )

def from_openweathermap(data: Dict) -> WeatherLog:
    return WeatherLog(
        city=data["name"],
        temperature_celsius=float(data["main"]["temp"]) - 273.15,  # Kelvin → Celsius
        description=data["weather"][0]["description"],
        source_provider="openweathermap"
    )

def from_weatherapi(data: Dict) -> WeatherLog:
    return WeatherLog(
        city=data["location"]["name"],
        temperature_celsius=float(data["current"]["temp_c"]),
        description=data["current"]["condition"]["text"],
        source_provider="weatherapi"
    )
