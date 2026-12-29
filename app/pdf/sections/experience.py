from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from app.models.experience import Experience
from app.models.resume import Resume
from app.pdf.components import (
    bullet_list,
    paragraph,
    section_heading,
    tag_table,
)
from app.pdf.styles import (
    BORDER_COLOR,
    CONTENT_WIDTH,
    PRIMARY_COLOR,
    STYLES,
)
from app.utils.formatters import (
    format_location,
    format_period,
)


def _render_role(role) -> list:
    """Render an individual position within a company."""

    elements = []

    elements.append(
        paragraph(role.position, "subheading")
    )

    if role.department:
        elements.append(
            paragraph(f"Department: {role.department}", "muted")
        )

    period = format_period(role.period)

    if period:
        elements.append(
            paragraph(period, "muted")
        )

    if role.responsibilities:
        elements.extend(bullet_list(role.responsibilities))

    if role.achievements:
        elements.append(
            paragraph("Key Achievements", "subheading")
        )
        elements.extend(bullet_list(role.achievements))

    if role.technologies:
        elements.append(
            paragraph("Technologies", "muted")
        )

        table = tag_table(role.technologies, columns=4)

        if table:
            elements.append(table)

    return elements


def _render_experience_item(experience: Experience) -> list:
    """Render one company or employment entry."""

    elements = []

    company_name = experience.company

    elements.append(
        paragraph(company_name, "subheading")
    )

    # Position and employment type
    position_parts = []

    if experience.position:
        position_parts.append(experience.position)

    if experience.employment_type:
        position_parts.append(experience.employment_type)

    if position_parts:
        elements.append(
            paragraph(" | ".join(position_parts), "body")
        )

    # Company metadata
    metadata = []

    period = format_period(experience.period)

    if period:
        metadata.append(period)

    location = format_location(experience.location)

    if location:
        metadata.append(location)

    if experience.client:
        metadata.append(f"Client: {experience.client}")

    if experience.status:
        metadata.append(experience.status)

    if metadata:
        elements.append(
            paragraph(" | ".join(metadata), "muted")
        )

    # Company-level responsibilities
    if experience.responsibilities:
        elements.extend(
            bullet_list(experience.responsibilities)
        )

    # Company-level achievements
    if experience.achievements:
        elements.append(
            paragraph("Key Achievements", "subheading")
        )

        elements.extend(
            bullet_list(experience.achievements)
        )

    # Nested roles
    for role in experience.roles:
        elements.append(Spacer(1, 2 * mm))
        elements.extend(_render_role(role))

    # Technologies
    if experience.technologies:
        elements.append(
            paragraph("Technologies", "muted")
        )

        table = tag_table(
            experience.technologies,
            columns=4,
        )

        if table:
            elements.append(table)

    # Company website and portfolio links
    links = []

    if experience.links.company_website:
        links.append(
            f'<link href="{experience.links.company_website}" '
            f'color="#2874A6">Company Website</link>'
        )

    if experience.links.portfolio:
        links.append(
            f'<link href="{experience.links.portfolio}" '
            f'color="#2874A6">Portfolio</link>'
        )

    if links:
        elements.append(
            Paragraph(
                " | ".join(links),
                STYLES["muted"]
            )
        )

    return elements


def render_experience(resume: Resume) -> list:
    """Render the complete professional experience section."""

    elements = []

    if not resume.experience:
        return elements

    elements.extend(
        section_heading("Professional Experience")
    )

    for index, experience in enumerate(resume.experience):
        content = _render_experience_item(experience)

        table = Table(
            [[content]],
            colWidths=[CONTENT_WIDTH],
        )

        table.setStyle(
            TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LINEBEFORE", (0, 0), (0, -1), 1.5, PRIMARY_COLOR),
                ("LINEBELOW", (0, 0), (-1, -1), 0.4, BORDER_COLOR),
            ])
        )

        elements.append(table)

        if index < len(resume.experience) - 1:
            elements.append(Spacer(1, 3 * mm))

    return elements
