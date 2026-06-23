from ics import Calendar, Event
from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo

default_duration = timedelta(hours=1)

def clean_time(t):
    return t if t else None

def build_dt(date_str, time_str):
    if not date_str:
        return None
    
    # All times assumed America/New_York
    tz = ZoneInfo("America/New_York")

    if time_str:
        dt = datetime.strptime(
            f"{date_str} {time_str}",
            "%Y-%m-%d %H:%M"
        )
        return dt.replace(tzinfo=tz)

    # ALL-DAY CASE → convert to date, not string
    return datetime.strptime(date_str, "%Y-%m-%d").date()


def to_event_object(event: dict) -> Event:
    e = Event()
    e.name = event.get("title", "")

    start_time = event.get("start_time") or None
    end_time = event.get("end_time") or None

    tz = ZoneInfo("America/New_York")

    # CASE 1: ALL-DAY EVENT
    if not start_time and not end_time:
        start = datetime.strptime(event["start_date"], "%Y-%m-%d").date()
        end = datetime.strptime(event["end_date"], "%Y-%m-%d").date()

        e.begin = start
        e.end = end
        e.make_all_day()

        return e

    # CASE 2: TIMED EVENT
    start = datetime.strptime(
        f"{event['start_date']} {start_time or '00:00'}",
        "%Y-%m-%d %H:%M"
    ).replace(tzinfo=tz)

    # missing end_time → default duration
    if not end_time:
        end = start + default_duration
    else:
        end = datetime.strptime(
            f"{event['end_date']} {end_time}",
            "%Y-%m-%d %H:%M"
        ).replace(tzinfo=tz)

    # safe guard to prevent end before start errors
    if end <= start:
        end = start + default_duration

    e.begin = start
    e.end = end

    return e


def build_calendar(event: dict) -> Calendar:
    cal = Calendar()
    cal.events.add(to_event_object(event))
    return cal


def save_ics(event: dict, filename="event.ics"):
    cal = build_calendar(event)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(cal.serialize())