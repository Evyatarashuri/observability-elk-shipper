# app/use_cases/collect_and_ship.py
from typing import List
from app.domain.weather import WeatherLog
from app.tasks.shipper_tasks import ship_to_logzio, ship_to_elastic

def collect_and_ship(records: List[WeatherLog]) -> None:
    if not records:
        return

    payload = [r.to_dict() for r in records]

    ship_to_logzio.delay(payload)
    ship_to_elastic.delay(payload)
