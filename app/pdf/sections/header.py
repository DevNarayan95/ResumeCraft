from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from app.models.resume import Resume
from app.pdf.components import safe_text
from app.pdf.styles import (
    CONTENT_WIDTH,
    SECONDARY_COLOR,
    STYLES,
)
from app.utils.formatters import (
    format_location,
    normalize_url,
)


def _link(label: str, url: str | None) -> str:
    """Create a safe clickable PDF link."""

    normalized_url = normalize_url(url)

    if not normalized_url:
        return safe_text(label)

    return (
        f'<link href="{safe_text(normalized_url)}" '
        f'color="#2874A6">{safe_text(label)}</link>'
    )


def render_header(resume: Resume) -> list:
    """Render the resume identity and contact section."""

    elements = []

    # Candidate name
    elements.append(
        Paragraph(
            safe_text(resume.name),
            STYLES["name"],
        )
    )

    # Professional title
    elements.append(
        Paragraph(
            safe_text(resume.title),
            STYLES["title"],
        )
    )

    contact = resume.contact

    # Location
    location = format_location(contact.location)

    contact_items = []

    if location:
        contact_items.append(safe_text(location))

    # Phone
    if contact.phone:
        phone = contact.phone.display or contact.phone.number

        if phone:
            contact_items.append(safe_text(phone))

    # Email
    if contact.email:
        contact_items.append(
            f'<link href="mailto:{safe_text(contact.email)}" '
            f'color="#2874A6">{safe_text(contact.email)}</link>'
        )

    # Availability
    if contact.availability and contact.availability.status:
        contact_items.append(
            safe_text(contact.availability.status)
        )

    if contact_items:
        elements.append(
            Paragraph(
                " &nbsp;|&nbsp; ".join(contact_items),
                STYLES["contact"]
            )
        )

    # Website and portfolio
    profile_links = []

    if contact.website:
        link = _link(
            contact.website.label or "Website",
            contact.website.url
        )

        profile_links.append(link)

    if contact.portfolio:
        link = _link(
            contact.portfolio.label or "Portfolio",
            contact.portfolio.url,
        )

        profile_links.append(link)

    # Social profiles
    social_links = contact.social_links.model_dump()

    for social_name, social_link in social_links.items():
        if not social_link:
            continue

        label = social_link.get(
            "label") or social_name.replace("_", " ").title()

        link = _link(
            label,
            social_link.get("url"),
        )

        if social_link.get("url"):
            profile_links.append(link)

    if profile_links:
        elements.append(Spacer(1, 2 * mm))

        elements.append(
            Paragraph(
                " &nbsp;|&nbsp; ".join(profile_links),
                STYLES["contact"]
            )
        )

    # Accent divider
    elements.append(Spacer(1, 3 * mm))

    divider = Table(
        [[""]],
        colWidths=[CONTENT_WIDTH],
        rowHeights=[1.2],
    )

    divider.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), SECONDARY_COLOR),
            ("LINEBELOW", (0, 0), (-1, -1), 1.2, SECONDARY_COLOR),
        ])
    )

    elements.append(divider)
    elements.append(Spacer(1, 3 * mm))

    return elements
