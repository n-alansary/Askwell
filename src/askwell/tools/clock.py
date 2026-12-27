"""Date and time tool."""

from datetime import datetime
from zoneinfo import ZoneInfo


def get_current_time(timezone: str) -> str:
    """Get the current date and time in a timezone.

    Args:
        timezone: IANA timezone name, for example "Africa/Cairo".
    """
    try:
        now = datetime.now(ZoneInfo(timezone))
    except (KeyError, ValueError, OSError):
        return f"Unknown timezone: {timezone}"
    return now.strftime("%A, %d %B %Y, %H:%M")
