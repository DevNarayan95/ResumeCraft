from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from app.pdf.styles import (
    BORDER_COLOR,
    CONTENT_WIDTH,
    SECONDARY_COLOR,
    STYLES,
    TEXT_COLOR,
    FONT_NAME,
)


def safe_text(value: object) -> str:
    """Escape dynamic text before inserting it into ReportLab Paragraph markup."""

    if value is None:
        return ""

    return escape(str(value))


def paragraph(
    text: object,
    style: str = "body",
) -> Paragraph:
    """Create a paragraph using a centralized resume style."""

    return Paragraph(
        safe_text(text),
        STYLES[style]
    )


def rich_paragraph(
    markup: str,
    style: str = "body",
) -> Paragraph:
    """Create a paragraph when intentional ReportLab markup is required."""

    return Paragraph(
        markup,
        STYLES[style],
    )


def spacer(height: float = 2 * mm) -> Spacer:
    """Create vertical spacing."""

    return Spacer(1, height)


def section_heading(title: str) -> list:
    """Create a resume section heading with a divider."""

    return [
        Paragraph(
            safe_text(title.upper()),
            STYLES["section"],
        ),
        HRFlowable(
            width="100%",
            thickness=0.8,
            color=SECONDARY_COLOR,
            spaceBefore=0,
            spaceAfter=3 * mm,
        ),
    ]


def bullet_item(
    text: object,
    bullet_color=SECONDARY_COLOR,
) -> Paragraph:
    """Create a consistently styled bullet item."""

    return Paragraph(
        f'<font color="{bullet_color.hexval()}">.</font> '
        f'{safe_text(text)}',
        STYLES["bullet"],
    )


def bullet_list(items: list[str]) -> list:
    """Convert a list of strings into reusable bullet paragraphs."""

    return [
        bullet_item(item)
        for item in items
        if item and str(item).strip()
    ]


def tag_table(
    items: list[str],
    columns: int = 3,
) -> Table | None:
    """Render skills or technologies as compact table-based tags."""

    items = [
        str(item).strip()
        for item in items
        if item and str(item).strip()
    ]

    if not items:
        return None

    columns = max(1, columns)

    rows = []

    for index in range(0, len(items), columns):
        row = [
            Paragraph(
                safe_text(item),
                ParagraphStyle(
                    name="ResumeTag",
                    fontName=FONT_NAME,
                    fontSize=7.5,
                    leading=10,
                    textColor=TEXT_COLOR,
                    alignment=TA_CENTER,
                ),
            )
            for item in items[index:index + columns]
        ]

        while len(row) < columns:
            row.append("")

        rows.append(row)

    table = Table(
        rows,
        colWidths=[CONTENT_WIDTH / columns] * columns,
        hAlign="LEFT",
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F2F5F9")),
            ("BOX", (0, 0), (-1, -1), 0.4, BORDER_COLOR),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, BORDER_COLOR),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )

    return table


def into_table(
    rows: list[list],
    col_widths: list[float] | None = None,
) -> Table:
    """Create a reusable two-column information table."""

    table = Table(
        rows,
        colWidths=col_widths,
        hAlign="LEFT",
    )

    table.setStyle(
        TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ])
    )

    return table


def keep_together(elements: list) -> KeepTogether:
    """Keep related resume elements together when possible."""

    return KeepTogether(elements)
