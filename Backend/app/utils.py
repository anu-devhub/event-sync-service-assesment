# utils.py - Utility functions

import json
import re
from typing import Any
from datetime import datetime

GENERIC_ATTENDEE_KEYWORDS = {
    "multiple",
    "external-guests",
    "external guests",
    "guest",
    "guests",
    "attendee",
    "attendees",
    "unknown",
    "n/a"
}

def normalize_location(loc):
    if not loc:
        return None

    clean = str(loc).strip().lower()
    clean = re.sub(r'https?://\S+', '', clean)
    clean = re.sub(r'\bvirtual\b\s*-\s*', '', clean)
    clean = re.sub(r'\bzoom\b\s*-\s*', 'zoom ', clean)
    clean = re.sub(r'\s*-\s*(room|floor|conference room)\b.*', '', clean)
    clean = re.sub(r'\s+', ' ', clean)
    clean = clean.replace('hq - ', '').strip()
    return clean if clean else None


def normalize_title(title):
    if not title:
        return None

    clean = str(title).strip()
    clean = re.sub(r'[-–—]+\s*$', '', clean)
    clean = re.sub(r'\s+', ' ', clean)
    return clean.strip()


def _normalize_attendee_text(value):
    return re.sub(r'[^a-z0-9@]+', ' ', str(value).strip().lower()).strip()


def _name_matches_email(name, email):
    if not name or not email:
        return False

    name_tokens = [token for token in re.findall(r'\w+', name.lower()) if len(token) > 1]
    email_local = email.split('@', 1)[0].lower()
    return all(token in email_local for token in name_tokens)


def normalize_attendees(attendees):
    if not attendees:
        return []

    seen_emails = set()
    seen_names = set()
    normalized = []

    for attendee in attendees:
        if attendee is None:
            continue

        raw = str(attendee).strip()
        if not raw:
            continue

        text = _normalize_attendee_text(raw)
        if text in GENERIC_ATTENDEE_KEYWORDS:
            continue

        if '@' in raw:
            email = raw.lower()
            if email in seen_emails:
                continue
            seen_emails.add(email)
            normalized = [item for item in normalized if not _name_matches_email(item, email)]
            normalized.append(email)
            continue

        if any(_name_matches_email(raw, email) for email in seen_emails):
            continue

        normalized_name = raw
        norm_lower = normalized_name.lower()
        if norm_lower in seen_names:
            continue

        seen_names.add(norm_lower)
        normalized.append(normalized_name)

    return normalized


def choose_best_title(title_a, title_b):
    title_a = normalize_title(title_a) or ''
    title_b = normalize_title(title_b) or ''

    if not title_a:
        return title_b
    if not title_b:
        return title_a
    if title_a in title_b:
        return title_a
    if title_b in title_a:
        return title_b
    return title_a if len(title_a) <= len(title_b) else title_b