from datetime import datetime
from config.theme import COLORS

def format_timestamp(ts):
    """Formats a datetime object or string to a standardized string."""
    if isinstance(ts, str):
        try:
            ts = datetime.fromisoformat(ts)
        except ValueError:
            return ts
    return ts.strftime("%I:%M %p").lstrip('0')

def get_color_for_severity(severity):
    """Returns the theme color for a given severity level."""
    return COLORS.get(severity.lower(), COLORS["text_muted"])

def calculate_progress_color(score):
    if score < 20: return COLORS["safe"]
    if score < 35: return COLORS["low"]
    if score < 60: return COLORS["medium"]
    if score < 80: return COLORS["high"]
    return COLORS["critical"]
