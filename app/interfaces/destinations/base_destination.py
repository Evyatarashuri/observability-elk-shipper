# app/interfaces/destinations/base.py
from abc import ABC, abstractmethod
from typing import List, Dict

class Destination(ABC):
    """
    Abstract base class for all destinations.
    Each destination (Logz.io, Elastic, etc.) must implement the send method.
    """

    @abstractmethod
    def send(self, records: List[Dict]) -> None:
        """
        Send a batch of records to the destination.
        
        :param records: List of dictionaries, each representing a unified log entry
        """
        pass
