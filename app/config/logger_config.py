import logging
import os
from .settings import settings
from logzio.handler import LogzioHandler

def get_logger():
    logger = logging.getLogger("weather-logger")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        logzio_handler = LogzioHandler(
            token=settings.logz_token,
            url=settings.logz_listener,
            debug=True
        )
        logger.addHandler(logzio_handler)

        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        logger.addHandler(console_handler)

    return logger