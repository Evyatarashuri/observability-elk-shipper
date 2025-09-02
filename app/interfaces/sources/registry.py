# app/interfaces/sources/registry.py
from app.interfaces.sources.csv_source import CSVSource
from app.interfaces.sources.openweathermap import OpenWeatherMapSource
from app.interfaces.sources.weatherapi import WeatherAPISource
from app.config.settings import settings

SOURCE_MAP = {
    "file": lambda: CSVSource(filepath=settings.csv_file),
    "owm": lambda: OpenWeatherMapSource(cities=settings.owm_cities, api_key=settings.owm_api_key),
    "wapi": lambda: WeatherAPISource(cities=settings.wapi_cities, api_key=settings.wapi_api_key),
}
