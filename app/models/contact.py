from pydantic import Field

from app.models.common import (
    BaseResumeModel,
    Availability,
    Location,
    Phone,
    ProfileLink
)


class SocialLinks(BaseResumeModel):
    linkedin: ProfileLink | None = None
    github: ProfileLink | None = None
    stack_overflow: ProfileLink | None = None
    medium: ProfileLink | None = None
    dev: ProfileLink | None = None
    hugging_face: ProfileLink | None = None
    kaggle: ProfileLink | None = None
    credly: ProfileLink | None = None


class Contact(BaseResumeModel):
    location: Location | None = None

    availability: Availability = Field(
        default_factory=Availability
    )
    phone: Phone | None = None
    email: str | None = None

    website: ProfileLink | None = None
    portfolio: ProfileLink | None = None

    social_links: SocialLinks = Field(
        default_factory=SocialLinks
    )
