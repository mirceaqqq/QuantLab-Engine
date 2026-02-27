# core/logger.py
import logging

logging.basicConfig(
    filename="quantlab.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def log_event(event):
    logging.info(f"{type(event).__name__}: {event.__dict__}")