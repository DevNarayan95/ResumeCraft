from datetime import datetime, timedelta, timezone

from app.config import settings


def get_current_date():
    """Return the current date in configured logging timezone."""

    now = (
        datetime.now(timezone.utc)
        if settings.LOG_UTC
        else datetime.now()
    )

    return now.date()


def cleanup_old_logs() -> int:
    """
    Delete log files older than configured retention period.
    Returns:
        Number of deleted log files.
    """

    log_dir = settings.LOG_DIR
    retention_days = settings.LOG_RETENTION_DAYS

    cutoff_date = (
        datetime.now().date()
        - timedelta(days=retention_days)
    )

    deleted_count = 0

    pattern = f"{settings.LOG_FILE}_*.log"

    for log_file in log_dir.glob(pattern):
        try:
            date_part = log_file.stem.rsplit("_", 1)[-1]

            file_date = datetime.strptime(
                date_part,
                "%Y-%m-%d"
            ).date()

            if file_date < cutoff_date:
                log_file.unlink()
                deleted_count += 1

        except ValueError:
            # Ignore files that do not match our date format.
            continue

        except OSError:
            # Do not interrupt application startup because
            # an individual log file could not be deleted.
            continue

    return deleted_count
