import logging
from fastapi import FastAPI
from app.services.loader import load_crm_events, load_calendar_events
from app.services.normalizer import normalize_crm, normalize_calendar
from app.services.reconcile import reconcile_events

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/meetings")
def get_meetings():
    logger.info("Received request for /meetings endpoint")
    try:
        crm_raw = load_crm_events()
        cal_raw = load_calendar_events()
        logger.info(f"Loaded {len(crm_raw)} CRM events and {len(cal_raw)} calendar events")

        crm_events = [normalize_crm(e) for e in crm_raw]
        cal_events = [normalize_calendar(e) for e in cal_raw]
        logger.info(f"Normalized {len(crm_events)} CRM events and {len(cal_events)} calendar events")

        merged = reconcile_events(crm_events, cal_events)
        logger.info(f"Reconciled into {len(merged)} merged events")

        return {"data": merged}
    except Exception as e:
        logger.error(f"Error processing meetings: {str(e)}")
        raise