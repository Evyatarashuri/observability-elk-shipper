# app/celery.py
from celery import Celery
from app.config.settings import settings

celery_app = Celery(
    "shipper",
    broker=settings.broker_url,
    backend=settings.celery_result_backend,
    include=["app.tasks.shipper_tasks"],
)
