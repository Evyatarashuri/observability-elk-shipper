from abc import ABC, abstractmethod
from typing import List
from app.domain.weather import WeatherLog

class BaseSource(ABC):
    @abstractmethod
    def fetch(self) -> List[WeatherLog]:
        """Fetch and transform data into unified WeatherLog objects."""
        pass

# This file defines an abstract base class for weather data sources, enforcing a unified interface.
# Any subclass must implement the fetch method to return a list of WeatherLog objects.