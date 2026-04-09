import logging
import re
from datetime import timedelta
from app.utils import normalize_location, normalize_title

logger = logging.getLogger(__name__)

TIME_THRESHOLD = timedelta(minutes=30)


def title_similarity(t1, t2):
    if not t1 or not t2:
        return False

    t1_norm = normalize_title(t1).lower()
    t2_norm = normalize_title(t2).lower()
    if t1_norm in t2_norm or t2_norm in t1_norm:
        return True

    t1_words = set(re.findall(r"\w+", t1_norm))
    t2_words = set(re.findall(r"\w+", t2_norm))
    return len(t1_words & t2_words) >= 2


def is_match(event1, event2):
    if not event1.get("start_time") or not event2.get("start_time"):
        logger.debug(f"No start time for events {event1.get('id')} or {event2.get('id')}")
        return False

    time_diff = abs(event1["start_time"] - event2["start_time"])
    location1 = normalize_location(event1.get("location"))
    location2 = normalize_location(event2.get("location"))
    location_match = location1 and location2 and location1 == location2
    title_match = title_similarity(event1.get("title"), event2.get("title"))

    match = time_diff <= TIME_THRESHOLD and (title_match or location_match)
    if match:
        logger.info(f"Matched events: {event1['id']} ({event1['source']}) and {event2['id']} ({event2['source']})")
    return match