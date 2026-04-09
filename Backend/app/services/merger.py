import uuid
import logging
from app.utils import normalize_location, normalize_attendees, choose_best_title

logger = logging.getLogger(__name__)


def merge_events(event1, event2):
    logger.debug(f"Merging events: {event1['id']} and {event2['id']}")
    location_conflict = normalize_location(event1["location"]) != normalize_location(event2["location"])

    if location_conflict:
        logger.warning(f"Location conflict between {event1['id']} and {event2['id']}: '{event1['location']}' vs '{event2['location']}'")

    merged = {
        "id": str(uuid.uuid4()),
        "title": choose_best_title(event1.get("title"), event2.get("title")),
        "start_time": event1.get("start_time") or event2.get("start_time"),
        "location": {
            "value": (event1.get("location") or event2.get("location")) if not location_conflict else None,
            "conflict": location_conflict,
            "sources": {
                event1["source"]: event1.get("location"),
                event2["source"]: event2.get("location")
            }
        },
        "attendees": normalize_attendees(event1.get("attendees", []) + event2.get("attendees", [])),
        "sources": [event1["source"], event2["source"]],
        "match_confidence": 0.8
    }
    logger.info(f"Merged event created: {merged['id']} - {merged['title']}")
    return merged