# Sources

This folder contains implementations for **data ingestion** from various sources.  
Each source adapter knows how to fetch and parse raw data (e.g., CSV file, OpenWeatherMap API, WeatherAPI).  
All sources implement a common interface to keep the design extensible.
