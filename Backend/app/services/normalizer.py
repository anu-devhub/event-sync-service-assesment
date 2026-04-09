from datetime import datetime
from dateutil import parser
import logging
from app.utils import normalize_title, normalize_attendees

logger = logging.getLogger(__name__)


def normalize_crm(event):
    logger.debug(f"Normalizing CRM event: {event.get('crm_id')}")
    try:
        dt_str = f"{event.get('meeting_date')} {event.get('meeting_time') or '00:00'}"
        start_time = parser.parse(dt_str)
        if start_time:
            start_time = start_time.replace(tzinfo=None)
    except Exception as e:
        logger.warning(f"Failed to parse datetime for CRM event {event.get('crm_id')}: {str(e)}")
        start_time = None

    company = event.get("client_company") or ""
    title = f"{event.get('subject', '')} - {company}".strip()
    title = normalize_title(title)

    attendees = [event.get("client_name")] if event.get("client_name") else []
    attendees = normalize_attendees(attendees)

    normalized = {
        "id": event["crm_id"],
        "title": title,
        "start_time": start_time,
        "end_time": None,
        "attendees": attendees,
        "location": event.get("location"),
        "source": "CRM"
    }
    logger.debug(f"Normalized CRM event: {normalized['id']} - {normalized['title']}")
    return normalized


def normalize_calendar(event):
    logger.debug(f"Normalizing calendar event: {event.get('event_id')}")
    try:
        start_time = parser.parse(event.get("start_time"))
        end_time = parser.parse(event.get("end_time"))
        if start_time:
            start_time = start_time.replace(tzinfo=None)
        if end_time:
            end_time = end_time.replace(tzinfo=None)
    except Exception as e:
        logger.warning(f"Failed to parse datetime for calendar event {event.get('event_id')}: {str(e)}")
        start_time, end_time = None, None

    normalized = {
        "id": event["event_id"],
        "title": normalize_title(event.get("title")),
        "start_time": start_time,
        "end_time": end_time,
        "attendees": normalize_attendees(event.get("attendees", [])),
        "location": event.get("location"),
        "source": "CALENDAR"
    }
    logger.debug(f"Normalized calendar event: {normalized['id']} - {normalized['title']}")
    return normalized