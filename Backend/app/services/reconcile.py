from .matcher import is_match
from .merger import merge_events
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


def reconcile_events(crm_events, cal_events):
    logger.info(f"Starting reconciliation of {len(crm_events)} CRM events and {len(cal_events)} calendar events")
    merged = []
    used_cal = set()

    for crm in crm_events:
        matched = False

        for i, cal in enumerate(cal_events):
            if i in used_cal:
                continue

            if is_match(crm, cal):
                merged_event = merge_events(crm, cal)
                merged_event["match_confidence"] = 0.8
                merged.append(merged_event)
                used_cal.add(i)
                matched = True
                break

        if not matched:
            merged.append({
                "id": crm["id"],
                "title": crm["title"],
                "start_time": crm["start_time"],
                "location": {
                    "value": crm["location"],
                    "conflict": False,
                    "sources": {"CRM": crm["location"]}
                },
                "attendees": crm["attendees"],
                "sources": ["CRM"],
                "match_confidence": 1.0
            })
            logger.debug(f"Unmatched CRM event: {crm['id']} - {crm['title']}")

    # Add unmatched calendar events
    for i, cal in enumerate(cal_events):
        if i not in used_cal:
            merged.append({
                "id": cal["id"],
                "title": cal["title"],
                "start_time": cal["start_time"],
                "location": {
                    "value": cal["location"],
                    "conflict": False,
                    "sources": {"CALENDAR": cal["location"]}
                },
                "attendees": cal["attendees"],
                "sources": ["CALENDAR"],
                "match_confidence": 1.0
            })
            logger.debug(f"Unmatched calendar event: {cal['id']} - {cal['title']}")

    # Sort by start_time
    merged.sort(key=lambda x: x.get("start_time") or datetime.max)
    logger.info(f"Reconciliation complete: {len(merged)} total events ({len([m for m in merged if len(m['sources']) > 1])} merged, {len([m for m in merged if len(m['sources']) == 1])} unmatched)")

    return merged

