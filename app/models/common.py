from pydantic import BaseModel, ConfigDict


class BaseResumeModel(BaseModel):
    """Base model for all resume-related models."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        validate_assignment=True,
    )


class Location(BaseResumeModel):
    city: str | None = None
    state: str | None = None
    country: str | None = None


class Phone(BaseResumeModel):
    country_code: str | None = None
    number: str | None = None
    display: str | None = None


class Availability(BaseResumeModel):
    status: str | None = None
    remote: bool | None = None
    relocation: bool | None = None


class ProfileLink(BaseResumeModel):
    url: str | None = None
    label: str | None = None


class Period(BaseResumeModel):
    start: str
    end: str | None = None
    is_current: bool = False
