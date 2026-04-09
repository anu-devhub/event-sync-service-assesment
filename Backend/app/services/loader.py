import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_PATH = Path(__file__).resolve().parent.parent.parent / "data"


def load_crm_events():
    logger.info("Loading CRM events from file")
    try:
        with open(BASE_PATH / "crm_events.json") as f:
            data = json.load(f)
        logger.info(f"Successfully loaded {len(data)} CRM events")
        return data
    except Exception as e:
        logger.error(f"Error loading CRM events: {str(e)}")
        raise


def load_calendar_events():
    logger.info("Loading calendar events from file")
    try:
        with open(BASE_PATH / "calendar_events.json") as f:
            data = json.load(f)
        logger.info(f"Successfully loaded {len(data)} calendar events")
        return data
    except Exception as e:
        logger.error(f"Error loading calendar events: {str(e)}")
        raise