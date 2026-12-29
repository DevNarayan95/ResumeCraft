from reportlab.platypus import Spacer

from app.models.resume import Resume
from app.pdf.components import (
    bullet_list,
    paragraph,
    section_heading,
    tag_table,
    rich_paragraph,
    safe_text,
)


def render_skills(resume: Resume) -> list:
    """Render categorized technical skills."""

    elements = []

    if not resume.skills:
        return elements

    elements.extend(section_heading("Technical Skills"))

    for category, skills in resume.skills.items():
        if not skills:
            continue

        elements.append(
            rich_paragraph(
                f"<b>{safe_text(category)}</b>",
                "subheading",
            )
        )

        table = tag_table(skills, columns=3)

        if table:
            elements.append(table)
            elements.append(Spacer(1, 2))

    return elements


def render_technical_highlights(resume: Resume) -> list:
    """Render categorized technical highlights."""

    elements = []

    if not resume.technical_highlights:
        return elements

    elements.extend(section_heading("Technical Highlights"))

    for category, highlights in resume.technical_highlights.items():
        if not highlights:
            continue

        elements.append(
            paragraph(category, "subheading")
        )

        elements.extend(bullet_list(highlights))

        elements.append(Spacer(1, 2))

    return elements
