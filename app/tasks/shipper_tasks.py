# app/tasks/shipper_tasks.py
import json
import requests
from elasticsearch import Elasticsearch, helpers
from app.celery import celery_app
from app.config.settings import settings
from app.config.logger_config import get_logger

logger = get_logger()

# --- Ship to Logz.io ---
@celery_app.task(bind=True, max_retries=settings.max_retries)
def ship_to_logzio(self, records):
    url = f"{settings.logz_listener}/?token={settings.logz_token}"
    headers = {"Content-Type": "application/json"}
    body = "\n".join(json.dumps(r) for r in records)

    try:
        resp = requests.post(url, headers=headers, data=body, timeout=10)
        resp.raise_for_status()
        logger.info(f"Successfully shipped {len(records)} records to Logz.io")
    except Exception as e:
        logger.error(f"Logz.io error: {e}")
        raise self.retry(exc=e, countdown=settings.retry_delay)


# --- Ship to Elastic ---
@celery_app.task(bind=True, max_retries=settings.max_retries)
def ship_to_elastic(self, records):
    try:
        client = Elasticsearch([settings.elastic_url])
        actions = [{"_index": settings.elastic_index, "_source": r} for r in records]
        helpers.bulk(client, actions)
        logger.info(f"Successfully shipped {len(records)} records to Elastic")
    except Exception as e:
        logger.error(f"Elastic error: {e}")
        raise self.retry(exc=e, countdown=settings.retry_delay)
