from typing import List, Dict
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
from .base_destination import Destination
from app.config.logger_config import get_logger

logger = get_logger()

class ElasticDestination(Destination):
    def __init__(self, hosts: List[str], index: str):
        self.client = Elasticsearch(hosts)
        self.index = index
    
    def send(self, records: List[Dict]) -> None:
        if not records:
            return
        actions = [
            {"_index": self.index, "_source": r}
            for r in records
        ]
        try:
            # Bulk insert
            bulk(self.client, actions)
            logger.info(f"Successfully shipped {len(records)} records to Elasticsearch index '{self.index}'")
        except Exception as e:
            logger.error(f"Failed to ship records to Elasticsearch index '{self.index}': {e}")
