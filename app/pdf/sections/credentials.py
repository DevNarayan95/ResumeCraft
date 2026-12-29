
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer

from app.config import settings
from app.models.resume import Resume
from app.pdf.components import (
    bullet_list,
    paragraph,
    section_heading,
)
from app.pdf.styles import STYLES
from app.utils.formatters import (
    format_location,
    format_period,
    normalize_url,
)


def _link(label: str, url: str | None) -> str | None:
    """Create a clickable PDF link."""
    normalized_url = normalize_url(url)

    if not normalized_url:
        return None

    return (
        f'<link href="{normalized_url}" '
        f'color="#2874A6">{label}</link>'
    )


def render_education(resume: Resume) -> list:
    """Render education history."""
    elements = []

    if not resume.education:
        return elements

    elements.extend(section_heading("Education"))

    for education in resume.education:
        elements.append(
            paragraph(education.degree, "subheading")
        )

        if education.field:
            elements.append(
                paragraph(education.field, "body")
            )

        elements.append(
            paragraph(education.institution, "body")
        )

        metadata = [
            format_period(education.period),
            format_location(education.location),
        ]

        metadata = [item for item in metadata if item]

        if metadata:
            elements.append(
                paragraph(" | ".join(metadata), "muted")
            )

        if education.grade:
            grade = education.grade

            grade_text = str(grade.value or "")

            if grade.scale is not None:
                grade_text += f" / {grade.scale}"

            if grade_text.strip():
                elements.append(
                    paragraph(f"Grade: {grade_text}", "muted")
                )

        if education.description:
            elements.extend(
                bullet_list(education.description)
            )

        elements.append(Spacer(1, 2 * mm))

    return elements


def render_certifications(resume: Resume) -> list:
    """Render professional certifications."""
    elements = []

    if not settings.INCLUDE_CERTIFICATIONS:
        return elements

    if not resume.certifications:
        return elements

    elements.extend(
        section_heading("Certifications")
    )

    for certification in resume.certifications:
        elements.append(
            paragraph(certification.name, "subheading")
        )

        provider = " | ".join(
            value
            for value in [
                certification.provider,
                certification.platform,
            ]
            if value
        )

        if provider:
            elements.append(
                paragraph(provider, "muted")
            )

        if certification.dates:
            date_parts = []

            if certification.dates.issued:
                date_parts.append(
                    f"Issued: {certification.dates.issued}"
                )

            if certification.dates.expires:
                date_parts.append(
                    f"Expires: {certification.dates.expires}"
                )

            if date_parts:
                elements.append(
                    paragraph(" | ".join(date_parts), "muted")
                )

        if certification.credential:
            credential = certification.credential

            if credential.id:
                elements.append(
                    paragraph(
                        f"Credential ID: {credential.id}",
                        "muted",
                    )
                )

            credential_link = _link(
                "Verify Credential",
                credential.url,
            )

            if credential_link:
                elements.append(
                    Paragraph(
                        credential_link,
                        STYLES["muted"],
                    )
                )

        if certification.skills:
            elements.append(
                paragraph(
                    "Skills: " + ", ".join(certification.skills),
                    "muted",
                )
            )

        elements.append(Spacer(1, 2 * mm))

    return elements


def render_languages(resume: Resume) -> list:
    """Render language proficiency."""
    elements = []

    if not resume.languages:
        return elements

    elements.extend(
        section_heading("Languages")
    )

    for language in resume.languages:
        details = [language.name]

        if language.proficiency:
            details.append(language.proficiency)

        if language.proficiency_type:
            details.append(language.proficiency_type)

        if language.cefr_level:
            details.append(f"CEFR: {language.cefr_level}")

        elements.append(
            paragraph(" | ".join(details))
        )

    return elements


def render_publications(resume: Resume) -> list:
    """Render publications."""
    elements = []

    if not resume.publications:
        return elements

    elements.extend(
        section_heading("Publications")
    )

    for publication in resume.publications:
        elements.append(
            paragraph(publication.title, "subheading")
        )

        metadata = [
            publication.platform,
            publication.published_date,
        ]

        metadata = [item for item in metadata if item]

        if metadata:
            elements.append(
                paragraph(" | ".join(metadata), "muted")
            )

        if publication.topics:
            elements.append(
                paragraph(
                    "Topics: " + ", ".join(publication.topics),
                    "muted",
                )
            )

        publication_link = _link(
            "Read Publication",
            publication.url,
        )

        if publication_link:
            elements.append(
                Paragraph(
                    publication_link,
                    STYLES["muted"],
                )
            )

        elements.append(Spacer(1, 2 * mm))

    return elements


def render_open_source(resume: Resume) -> list:
    """Render open-source contributions."""
    elements = []

    if not resume.open_source_contributions:
        return elements

    elements.extend(
        section_heading("Open Source Contributions")
    )

    for contribution in resume.open_source_contributions:
        elements.append(
            paragraph(contribution.project, "subheading")
        )

        if contribution.organization:
            elements.append(
                paragraph(contribution.organization, "muted")
            )

        if contribution.contribution:
            elements.append(
                paragraph(contribution.contribution)
            )

        contribution_link = _link(
            "View Contribution",
            contribution.url,
        )

        if contribution_link:
            elements.append(
                Paragraph(
                    contribution_link,
                    STYLES["muted"],
                )
            )

        elements.append(Spacer(1, 2 * mm))

    return elements


def render_awards(resume: Resume) -> list:
    """Render awards and recognition."""
    elements = []

    if not resume.awards:
        return elements

    elements.extend(
        section_heading("Awards & Recognition")
    )

    for award in resume.awards:
        elements.append(
            paragraph(award.name, "subheading")
        )

        metadata = [
            award.issuer,
            award.date,
        ]

        metadata = [item for item in metadata if item]

        if metadata:
            elements.append(
                paragraph(" | ".join(metadata), "muted")
            )

        if award.description:
            elements.append(
                paragraph(award.description)
            )

        award_link = _link("View Details", award.url)

        if award_link:
            elements.append(
                Paragraph(
                    award_link,
                    STYLES["muted"],
                )
            )

        elements.append(Spacer(1, 2 * mm))

    return elements


def render_additional_information(resume: Resume) -> list:
    """Render career preferences and additional information."""
    if not settings.INCLUDE_ADDITIONAL_INFORMATION:
        return []

    elements = []

    preferences = resume.career_preferences
    additional = resume.additional_information

    has_preferences = any([
        preferences.preferred_roles,
        preferences.preferred_work_modes,
        preferences.employment_types,
    ])

    has_additional = any([
        additional.willing_to_relocate is not None,
        additional.open_to_remote is not None,
        additional.notice_period,
        additional.work_authorization,
    ])

    if not has_preferences and not has_additional:
        return elements

    elements.extend(
        section_heading("Additional Information")
    )

    if preferences.preferred_roles:
        elements.append(
            paragraph(
                "Preferred Roles: "
                + ", ".join(preferences.preferred_roles)
            )
        )

    if preferences.preferred_work_modes:
        elements.append(
            paragraph(
                "Preferred Work Modes: "
                + ", ".join(preferences.preferred_work_modes)
            )
        )

    if preferences.employment_types:
        elements.append(
            paragraph(
                "Employment Types: "
                + ", ".join(preferences.employment_types)
            )
        )

    if additional.willing_to_relocate is not None:
        value = "Yes" if additional.willing_to_relocate else "No"

        elements.append(
            paragraph(f"Willing to Relocate: {value}")
        )

    if additional.open_to_remote is not None:
        value = "Yes" if additional.open_to_remote else "No"

        elements.append(
            paragraph(f"Open to Remote Work: {value}")
        )

    if additional.notice_period:
        elements.append(
            paragraph(
                f"Notice Period: {additional.notice_period}"
            )
        )

    authorization = additional.work_authorization

    if authorization:
        if authorization.countries_authorized:
            elements.append(
                paragraph(
                    "Work Authorization: "
                    + ", ".join(authorization.countries_authorized)
                )
            )

        if authorization.visa_status:
            elements.append(
                paragraph(
                    f"Visa Status: {authorization.visa_status}"
                )
            )

        if authorization.requires_sponsorship:
            sponsorship = ", ".join(
                f"{country}: {'Required' if required else 'Not Required'}"
                for country, required
                in authorization.requires_sponsorship.items()
            )

            elements.append(
                paragraph(
                    f"Visa Sponsorship: {sponsorship}"
                )
            )

    return elements
