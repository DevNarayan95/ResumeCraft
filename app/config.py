from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        validate_default=True
    )

    # -------------------------
    # Application
    # -------------------------
    APP_NAME: str = "ResumeCraft"

    APP_ENV: Literal[
        "development",
        "testing",
        "staging",
        "production"
    ] = "development"

    DEBUG: bool = False

    # -------------------------
    # Logging
    # -------------------------
    LOG_LEVEL: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL"
    ] = "INFO"

    LOG_DIR: Path = BASE_DIR / "logs"

    LOG_FILE: str = "resume_craft"

    LOG_RETENTION_DAYS: int = Field(
        default=7,
        ge=1,
        le=365
    )

    LOG_CONSOLE_ENABLED: bool = True

    LOG_UTC: bool = False

    # -------------------------
    # PDF configuration
    # -------------------------
    OUTPUT_DIR: Path = BASE_DIR / "download"

    PDF_FILENAME: str = "resume.pdf"

    PDF_AUTHOR: str = "Narayan Shaw"

    PDF_PAGE_SIZE: Literal[
        "A4",
        "LETTER"
    ] = "A4"

    # -------------------------
    # Resume sections
    # -------------------------
    INCLUDE_PROJECTS: bool = True

    INCLUDE_CERTIFICATIONS: bool = True

    INCLUDE_ADDITIONAL_INFORMATION: bool = True

    # -------------------------
    # Validators
    # -------------------------
    @field_validator("APP_NAME")
    @classmethod
    def validate_app_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("APP_NAME cannot be empty.")

        return value

    @field_validator("PDF_FILENAME")
    @classmethod
    def validate_pdf_filename(cls, value: str) -> str:
        value = value.strip()

        if not value.lower().endswith(".pdf"):
            raise ValueError(
                "PDF_FILENAME must have a .pdf extension."
            )

        if Path(value).name != value:
            raise ValueError(
                "PDF_FILENAME must be a filename, not a path."
            )

        return value

    @field_validator("LOG_FILE")
    @classmethod
    def validate_log_file(cls, value: str) -> str:
        value = value.strip()

        if not value or Path(value).name != value:
            raise ValueError(
                "LOG_FILE must be a valid filename prefix."
            )

        return value

    # -------------------------
    # Directory management
    # -------------------------
    def create_directories(self) -> None:
        """Create required application directories."""

        self.LOG_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        self.OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )


# -------------------------
# Settings Instance
# -------------------------
settings = Settings()
settings.create_directories()
