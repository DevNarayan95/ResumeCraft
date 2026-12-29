from datetime import datetime
from urllib.parse import urlsplit

from app.models.common import Location, Period


def format_date(value: str | None) -> str:
    """Format common date representations for resume display."""

    if not value:
        return ""

    value = str(value).strip()

    date_formats = [
        "%Y-%m-%d",
        "%Y-%m",
        "%Y",
        "%d-%m-%Y",
        "%m/%Y",
        "%d/%m/%Y",
    ]

    for date_format in date_formats:
        try:
            parsed = datetime.strptime(value, date_format)

            if date_format == "%Y":
                return parsed.strftime("%Y")

            if date_format == "%Y-%m":
                return parsed.strftime("%b %Y")

            return parsed.strftime("%b %Y")

        except ValueError:
            continue

    return value


def format_period(period: Period | None) -> str:
    """Format an employment, project, or education period."""

    if not period:
        return ""

    start = format_date(period.start)

    if period.is_current:
        end = "Present"
    else:
        end = format_date(period.end)

    if start and end:
        return f"{start} - {end}"

    return start or end


def format_location(location: Location | None) -> str:
    """Combine available location fields into a readable string."""

    if not location:
        return ""

    parts = [
        location.city,
        location.state,
        location.country,
    ]

    return ", ".join(
        part.strip()
        for part in parts
        if part and part.strip()
    )


def normalize_url(url: str | None) -> str | None:
    """Normalize a URL by adding HTTPS when no scheme is supplied."""

    if not url:
        return None

    url = url.strip()

    if not url:
        return None

    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"

    parsed = urlsplit(url)

    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return None

    return url


def format_list(items: list[str] | None, separator: str = ", ") -> str:
    """Convert a list of strings into a readable single-line value."""

    if not items:
        return ""

    return separator.join(
        str(item).strip()
        for item in items
        if item and str(item).strip()
    )


def format_optional(value: object | None, fallback: str = "") -> str:
    """Safely format optional values."""

    if value is None:
        return fallback

    result = str(value).strip()

    return result or fallback
