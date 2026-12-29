from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Spacer,
    TableStyle,
    Table,
)

from app.config import settings
from app.models.projects import Project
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
    LIGHT_BACKGROUND,
    PRIMARY_COLOR,
    STYLES,
)
from app.utils.formatters import normalize_url, format_period


def _project_link(label: str, url: str | None) -> str | None:
    """Create a clickable project link."""

    normalized_url = normalize_url(url)

    if not normalized_url:
        return None

    return (
        f'<link href="{normalized_url}" '
        f'color="#2874A6">{label}</link>'
    )


def _render_project(project: Project) -> list:
    """Render an individual project."""

    elements = []

    # Project name
    project_name = project.name

    if project.featured:
        project_name = f'* {project_name}'

    elements.append(
        paragraph(project_name, "subheading")
    )

    # Project metadata
    metadata = []

    if project.category:
        metadata.append(project.category)

    if project.type:
        metadata.append(project.type)

    if project.role:
        metadata.append(f"Role: {project.role}")

    if project.client:
        metadata.append(f"Client: {project.client}")

    period = format_period(project.period)

    if period:
        metadata.append(period)

    if metadata:
        elements.append(
            paragraph(" | ".join(metadata), "muted")
        )

    # Project status
    if project.status:
        elements.append(
            paragraph(f"Status: {project.status}", "muted")
        )

    # Problem statement
    if project.problem_statement:
        elements.append(
            paragraph("Problem Statement", "subheading")
        )

        elements.append(
            paragraph(project.problem_statement)
        )

    # Description
    if project.description:
        elements.append(
            paragraph("Description", "subheading")
        )

        elements.extend(
            bullet_list(project.description)
        )

    # Key features
    if project.key_features:
        elements.append(
            paragraph("Key Features", "subheading")
        )

        elements.extend(
            bullet_list(project.key_features)
        )

    # Architecture
    if project.architecture:
        elements.append(
            paragraph("Architecture", "subheading")
        )

        elements.extend(
            bullet_list(project.architecture)
        )

    # Impact
    if project.impact:
        elements.append(
            paragraph("Impact", "subheading")
        )

        elements.extend(
            bullet_list(project.impact)
        )

    # Technologies
    if project.technologies:
        elements.append(
            paragraph("Technologies", "muted")
        )

        technology_table = tag_table(
            project.technologies,
            columns=4
        )

        if technology_table:
            elements.append(technology_table)

    # Project links
    project_links = project.links

    links = [
        _project_link("GitHub", project_links.github),
        _project_link("Live Demo", project_links.live_demo),
        _project_link("Project", project_links.project_url),
        _project_link("Documentation", project_links.documentation),
    ]

    links = [link for link in links if link]

    if links:
        elements.append(Spacer(1, 2 * mm))

        elements.append(
            Paragraph(
                " | ".join(links),
                STYLES["muted"]
            )
        )

    return elements


def render_projects(resume: Resume) -> list:
    """Render projects while respecting project visibility settings."""

    elements = []

    if not settings.INCLUDE_PROJECTS:
        return elements

    visible_projects = [
        project
        for project in resume.projects
        if not project.confidential
        and project.visibility != "private"
    ]

    if not visible_projects:
        return elements

    # Featured projects first, followed by priority.
    visible_projects.sort(
        key=lambda project: (
            not project.featured,
            project.priority,
        )
    )

    elements.append(
        section_heading("Selected Projects")
    )

    for index, project in enumerate(visible_projects):
        content = _render_project(project)

        table = Table(
            [[content]],
            colWidths=[CONTENT_WIDTH],
        )

        table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BACKGROUND),
                ("BOX", (0, 0), (-1, -1), 0.4, BORDER_COLOR),
                ("LINEBEFORE", (0, 0), (0, -1), 1.5, PRIMARY_COLOR),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ])
        )

        elements.append(table)

        if index < len(visible_projects) - 1:
            elements.append(Spacer(1, 3 * mm))

    return elements
