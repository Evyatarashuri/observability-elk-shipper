# app/interfaces/sources/csv_source.py
import csv
from pathlib import Path
from typing import List
from app.domain.weather import WeatherLog

class CSVSource:
    def __init__(self, *, filepath: str):
        self.filepath = Path(filepath)

    def fetch(self) -> List[WeatherLog]:
        results: List[WeatherLog] = []
        with self.filepath.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                results.append(
                    WeatherLog(
                        city=row["city"],
                        temperature_celsius=float(row["temperature"]),
                        description=row["description"],
                        source_provider="file",
                    )
                )
        return results
