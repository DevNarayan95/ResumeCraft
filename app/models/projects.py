from pydantic import Field

from app.models.common import (
    BaseResumeModel,
    Period
)


class ProjectLinks(BaseResumeModel):
    github: str | None = None
    live_demo: str | None = None
    project_url: str | None = None
    documentation: str | None = None


class Project(BaseResumeModel):
    name: str
    type: str | None = None
    category: str | None = None
    client: str | None = None
    role: str | None = None

    period: Period | None = None
    status: str | None = None

    problem_statement: str | None = None

    description: list[str] = Field(
        default_factory=list
    )

    key_features: list[str] = Field(
        default_factory=list
    )

    architecture: list[str] = Field(
        default_factory=list
    )

    impact: list[str] = Field(
        default_factory=list
    )

    technologies: list[str] = Field(
        default_factory=list
    )

    links: ProjectLinks = Field(
        default_factory=ProjectLinks
    )

    visibility: str | None = None
    confidential: bool = False
    featured: bool = False
    priority: int = Field(
        default=100,
        ge=0
    )
