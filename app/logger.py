import logging
import time

from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

from app.config import settings
from app.utils.log_utils import (
    cleanup_old_logs,
    get_current_date
)


class DailyFileHandler(TimedRotatingFileHandler):
    """
    Daily rotating file handler.
    Creates files such as:
        resume_craft_2026-12-20.log
        resume_craft_2026-12-30.log
    """

    def __init__(self):
        self.log_prefix = settings.LOG_FILE

        filename = self._get_filename()

        super().__init__(
            filename=str(filename),
            when="midnight",
            interval=1,
            backupCount=0,
            encoding="utf-8",
            utc=settings.LOG_UTC,
            delay=False
        )

    def _get_filename(self) -> Path:
        current_date = get_current_date().strftime("%Y-%m-%d")

        return (
            settings.LOG_DIR
            / f"{self.log_prefix}_{current_date}.log"
        )

    def doRollover(self):
        if self.stream:
            self.stream.close()
            self.stream = None

        # Switch to today's date-based filename.
        self.baseFilename = str(
            self._get_filename().resolve()
        )

        # Calculate the next midnight rollover.
        current_time = int(time.time())

        self.rolloverAt = self.computeRollover(current_time)

        if not self.delay:
            self.stream = self._open()

        cleanup_old_logs()


def setup_logger(name: str = "resume_craft") -> logging.Logger:
    logger = logging.getLogger(name)

    # Prevent duplicate handler registration.
    if logger.handlers:
        return logger

    logger.setLevel(
        getattr(
            logging,
            settings.LOG_LEVEL,
            logging.INFO
        )
    )

    logger.disabled = False

    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(filename)s:%(lineno)d | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # -------------------------
    # File handler
    # -------------------------

    cleanup_old_logs()

    file_handler = DailyFileHandler()

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    # -------------------------
    # Console handler
    # -------------------------

    if settings.LOG_CONSOLE_ENABLED:
        console_handler = logging.StreamHandler()

        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)

    logger.propagate = False

    return logger


logger = setup_logger()
