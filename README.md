
# Overview

This project demonstrates an observability pipeline that collects data from multiple sources (APIs and CSV files), transforms it into a unified format, and ships it to external destinations such as Elasticsearch and Logz.io.
The stack includes Celery workers with Redis as broker, Elasticsearch for log storage, and Kibana for visualization.

## Features
- Modular source architecture (easily add new sources).
- Unified data model for normalized weather logs.
- Configurable via `.env`.
- Reliable shipping to Logz.io (batch + retry handling).
- Graceful shutdown (final flush on exit).
- Unit tests for transformation and CSV parsing.
- Dockerized for portability.


## Configuration

Create a `.env` file in the project root (do not commit this file).
Use the provided example.env as a reference:

```env
# Logz.io
LOGZ_TOKEN=your_logzio_token
LOGZ_LISTENER=https://listener.logz.io:8071

# Elastic
ELASTIC_URL=http://elasticsearch:9200
ELASTIC_INDEX=weather-logs

# Redis / Celery
BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/1

# Data Sources
DATA_SOURCES=owm,wapi,file
CSV_FILE=/app/weather_data.csv
OWM_API_KEY=your_owm_api_key
WAPI_API_KEY=your_wapi_api_key
'''
