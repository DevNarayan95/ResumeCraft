from pydantic import Field

from app.models.common import BaseResumeModel


class ProfessionalProfile(BaseResumeModel):
    headline: str
    career_level: str | None = None
    total_experience: str | None = None

    specialization: list[str] = Field(default_factory=list)
    target_roles: list[str] = Field(default_factory=list)
    professional_focus: list[str] = Field(default_factory=list)


class AchievementMetrics(BaseResumeModel):
    value: int | float | str | None = None
    unit: str | None = None

    leads: str | None = None
    records_per_execution: str | None = None
    improvement: str | None = None
    business_rules: str | None = None


class KeyAchievement(BaseResumeModel):
    title: str
    description: str | None = None
    category: str | None = None
    metric: AchievementMetrics | None = None
    featured: bool = False


class Profile(BaseResumeModel):
    professional_profile: ProfessionalProfile
    summary: str

    key_achievements: list[KeyAchievement] = Field(
        default_factory=list
    )

    technical_highlights: dict[str, list[str]] = Field(
        default_factory=dict
    )

    professional_strengths: list[str] = Field(
        default_factory=list
    )

    skills: dict[str, list[str]] = Field(
        default_factory=dict
    )
