from pydantic import Field

from app.models.common import (
    BaseResumeModel,
    Location,
    Period
)


class Grade(BaseResumeModel):
    value: float | str | None = None
    scale: float | str | None = None


class Education(BaseResumeModel):
    degree: str
    field: str | None = None
    institution: str

    period: Period

    grade: Grade | None = None
    location: Location | None = None

    description: list[str] = Field(
        default_factory=list
    )


class Credential(BaseResumeModel):
    id: str | None = None
    url: str | None = None


class CertificationDates(BaseResumeModel):
    issued: str | None = None
    expires: str | None = None


class Certification(BaseResumeModel):
    name: str
    platform: str | None = None
    provider: str | None = None

    credential: Credential | None = None
    dates: CertificationDates | None = None

    skills: list[str] = Field(
        default_factory=list
    )


class Language(BaseResumeModel):
    name: str
    proficiency: str | None = None
    proficiency_type: str | None = None
    cefr_level: str | None = None


class Publication(BaseResumeModel):
    title: str
    platform: str | None = None
    url: str | None = None
    published_date: str | None = None

    topics: list[str] = Field(
        default_factory=list
    )


class OpenSourceContribution(BaseResumeModel):
    project: str
    organization: str | None = None
    contribution: str | None = None
    url: str | None = None


class Award(BaseResumeModel):
    name: str
    issuer: str | None = None
    date: str | None = None
    description: str | None = None
    url: str | None = None
