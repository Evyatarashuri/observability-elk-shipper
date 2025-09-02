# # app/config.py
# import os
# from app.interfaces.sources.csv_source import CSVSource
# from app.interfaces.sources.openweathermap import OpenWeatherMapSource
# from app.interfaces.sources.weatherapi import WeatherAPISource

# from dotenv import load_dotenv

# load_dotenv()

# # Logz.io configuration
# LOGZ_TOKEN = os.getenv("LOGZ_TOKEN")
# LOGZ_LISTENER = os.getenv("LOGZ_LISTENER", "https://listener.logz.io:8071")

# # ElasticSearch configuration
# ELASTIC_URL = os.getenv("ELASTIC_URL", "http://elasticsearch:9200")
# ELASTIC_INDEX = os.getenv("ELASTIC_INDEX", "weather")

# # Sources configuration
# DATA_SOURCES = os.getenv("DATA_SOURCES", "owm,wapi,file").split(",")
# CSV_FILE = os.getenv("CSV_FILE", "weather_data.csv")
# OWM_API_KEY = os.getenv("OWM_API_KEY")
# WAPI_API_KEY = os.getenv("WAPI_API_KEY")

# # Redis configuration
# BROKER_URL = os.getenv("BROKER_URL", "redis://redis:6379/0")

# # utils
# MAX_RETRIES = int(os.getenv("MAX_RETRIES", "5"))
# RETRY_DELAY = int(os.getenv("RETRY_DELAY", "10"))
# POLL_INTERVAL = int(os.getenv("POLL_INTERVAL", "60"))

# # Celery
# BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0")
# CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/0")

# # Map source names to their implementations, change or add sources here
# SOURCE_MAP = {
#     "file": lambda: CSVSource(CSV_FILE),
#     "owm": lambda: OpenWeatherMapSource(["Tel Aviv", "Jerusalem"]),
#     "wapi": lambda: WeatherAPISource(["London", "Paris"]),
# }
