# app/config/settings.py
from pydantic_settings import BaseSettings
from pydantic import constr
from typing import List, Optional

class Settings(BaseSettings):
    # --- Logz.io ---
    logz_token: constr(min_length=10)
    logz_listener: str = "https://listener.logz.io:8071"

    # --- Elastic ---
    elastic_url: str = "http://elasticsearch:9200"
    elastic_index: str = "weather"

    # --- Sources ---
    data_sources: List[str] = ["owm", "wapi", "file"]
    csv_file: str = "weather_data.csv"
    owm_api_key: Optional[str] = None
    wapi_api_key: Optional[str] = None
    owm_cities: List[str] = ["Tel Aviv", "Jerusalem"]
    wapi_cities: List[str] = ["London", "Paris"]

    # --- Redis / Celery ---
    broker_url: str = "redis://redis:6379/0"
    celery_result_backend: str = "redis://redis:6379/1"

    # --- Utils ---
    max_retries: int = 5
    retry_delay: int = 10
    poll_interval: int = 60

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
