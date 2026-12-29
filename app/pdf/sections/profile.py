from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from app.models.resume import Resume
from app.pdf.components import (
    bullet_list,
    paragraph,
    section_heading,
)
from app.pdf.styles import (
    BORDER_COLOR,
    CONTENT_WIDTH,
    LIGHT_BACKGROUND,
    SECONDARY_COLOR,
    STYLES,
    FONT_NAME_BOLD,
)


def _format_metrics(metrics) -> str:
    """Convert achievement metrics into readable text."""

    if not metrics:
        return ""

    metric_data = metrics.model_dump(exclude_none=True)

    parts = []

    for key, value in metric_data.items():
        label = key.replace("_", " ").title()

        if key == "value" and metric_data.get("unit"):
            continue

        if key == "unit":
            continue

        if key == "value":
            parts.append(str(value))
        else:
            parts.append(f"{label}: {value}")

    value = metric_data.get("value")
    unit = metric_data.get("unit")

    if value is not None and unit:
        parts.insert(0, f"{value} {unit}")

    return " | ".join(parts)


def render_summary(resume: Resume) -> list:
    """Render the professional summary."""

    elements = []

    if not resume.summary:
        return elements

    elements.extend(section_heading("Professional Summary"))
    elements.append(paragraph(resume.summary))

    return elements


def render_achievements(resume: Resume) -> list:
    """Render key achievements with optional metric highlights."""

    elements = []

    achievements = resume.key_achievements

    if not achievements:
        return elements

    elements.extend(section_heading("Key Achievements"))

    for achievement in achievements:
        title = paragraph(achievement.title, "subheading")

        description = []

        if achievement.description:
            description.append(paragraph(achievement.description))

        metric_text = _format_metrics(achievement.metrics)

        if metric_text:
            metric_style = ParagraphStyle(
                name="AchievementMetric",
                parent=STYLES["muted"],
                textColor=SECONDARY_COLOR,
                fontName=FONT_NAME_BOLD,
            )

            description.append(
                Paragraph(metric_text, metric_style)
            )

        content = [title, *description]

        elements.append(
            Table(
                [[content]],
                colWidths=[CONTENT_WIDTH],
                style=TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BACKGROUND),
                    ("BOX", (0, 0), (-1, -1), 0.4, BORDER_COLOR),
                    ("LINEBEFORE", (0, 0), (0, -1), 2, SECONDARY_COLOR),
                    ("LEFTPADDING", (0, 0), (-1, -1), 7),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ]),
            )
        )

        elements.append(Spacer(1, 2 * mm))

    return elements


def render_strengths(resume: Resume) -> list:
    """Render professional strengths."""

    elements = []

    if not resume.professional_strengths:
        return elements

    elements.extend(section_heading("Professional Strengths"))
    elements.extend(bullet_list(resume.professional_strengths))

    return elements
