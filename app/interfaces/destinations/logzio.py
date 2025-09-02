# app/interfaces/destinations/logzio.py
import requests
import json
from .base_destination import Destination

class LogzioDestination(Destination):
    def __init__(self, token: str, listener: str):
        self.url = f"https://{listener}:8071/?token={token}"

    def send(self, records):
        body = "\n".join(json.dumps(r) for r in records)
        headers = {"Content-Type": "application/json"}
        requests.post(self.url, headers=headers, data=body, timeout=10)
