from pydantic import Field

from app.models.common import BaseResumeModel
from app.models.contact import Contact
from app.models.credentials import (
    Award,
    Certification,
    Education,
    Language,
    OpenSourceContribution,
    Publication
)
from app.models.experience import Experience
from app.models.profile import ProfessionalProfile, KeyAchievement
from app.models.projects import Project


class CareerPreferences(BaseResumeModel):
    preferred_roles: list[str] = Field(
        default_factory=list
    )
    preferred_work_modes: list[str] = Field(
        default_factory=list
    )
    employment_types: list[str] = Field(
        default_factory=list
    )


class WorkAuthorization(BaseResumeModel):
    countries_authorized: list[str] = Field(default_factory=list)
    requires_sponsorship: dict[str, bool] = Field(default_factory=dict)
    visa_status: str | None = None


class AdditionalInformation(BaseResumeModel):
    willing_to_relocate: bool | None = None
    open_to_remote: bool | None = None
    work_authorization: WorkAuthorization | None = None
    notice_period: str | None = None


class Resume(BaseResumeModel):
    # Basic information
    schema_version: str
    name: str
    title: str

    # Professional profile
    professional_profile: ProfessionalProfile
    summary: str
    key_achievements: list[KeyAchievement] = Field(default_factory=list)
    technical_highlights: dict[str, list[str]] = Field(default_factory=dict)
    professional_strengths: list[str] = Field(default_factory=list)
    skills: dict[str, list[str]] = Field(default_factory=dict)

    # Contact information
    contact: Contact

    # Professional experience
    experience: list[Experience] = Field(default_factory=list)

    # Projects
    projects: list[Project] = Field(default_factory=list)

    # Education and credentials
    education: list[Education] = Field(default_factory=list)
    certifications: list[Certification] = Field(default_factory=list)
    languages: list[Language] = Field(default_factory=list)

    # Additional professional contributions
    publications: list[Publication] = Field(default_factory=list)
    open_source_contributions: list[OpenSourceContribution] = Field(
        default_factory=list)
    awards: list[Award] = Field(default_factory=list)

    # Career preferences and additional information
    career_preferences: CareerPreferences = Field(
        default_factory=CareerPreferences)
    additional_information: AdditionalInformation = Field(
        default_factory=AdditionalInformation)
