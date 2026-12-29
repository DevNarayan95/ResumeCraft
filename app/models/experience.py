from pydantic import Field

from app.models.common import (
    BaseResumeModel,
    Location,
    Period
)


class ExperienceLinks(BaseResumeModel):
    company_website: str | None = None
    portfolio: str | None = None


class ExperienceRole(BaseResumeModel):
    position: str
    department: str | None = None

    period: Period | None = None

    responsibilities: list[str] = Field(
        default_factory=list
    )

    technologies: list[str] = Field(
        default_factory=list
    )

    achievements: list[str] = Field(
        default_factory=list
    )


class Experience(BaseResumeModel):
    company: str
    employment_type: str | None = None

    location: Location | None = None

    period: Period

    status: str | None = None
    client: str | None = None
    position: str | None = None

    responsibilities: list[str] = Field(
        default_factory=list
    )

    technologies: list[str] = Field(
        default_factory=list
    )

    achievements: list[str] = Field(
        default_factory=list
    )

    roles: list[ExperienceRole] = Field(
        default_factory=list
    )
    links: ExperienceLinks = Field(
        default_factory=ExperienceLinks
    )
