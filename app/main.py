# app/main.py
import time, signal, sys
from app.config.settings import settings
from app.config.logger_config import get_logger
from app.use_cases.collect_and_ship import collect_and_ship
from app.interfaces.sources.registry import SOURCE_MAP

logger = get_logger()
RUNNING = True

def signal_handler(sig, frame):
    global RUNNING
    logger.info("Shutdown signal received")
    RUNNING = False

def run():
    sources = [SOURCE_MAP[src]() for src in settings.data_sources]
    logger.info(f"Weather Shipper started with sources: {settings.data_sources}")

    while RUNNING:
        records = []
        for source in sources:
            try:
                records.extend(source.fetch())
            except Exception as e:
                logger.error(f"Error in {source.__class__.__name__}: {e}")

        if records:
            collect_and_ship(records)

        time.sleep(settings.poll_interval)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    try:
        run()
    except KeyboardInterrupt:
        sys.exit(0)
