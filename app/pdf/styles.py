from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4, LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm

from app.config import settings

# -------------------------
# Page configuration
# -------------------------
PAGE_SIZE = A4 if settings.PDF_PAGE_SIZE == "A4" else LETTER

PAGE_WIDTH, PAGE_HEIGHT = PAGE_SIZE

PAGE_MARGIN_LEFT = 17 * mm
PAGE_MARGIN_RIGHT = 17 * mm
PAGE_MARGIN_TOP = 15 * mm
PAGE_MARGIN_BOTTOM = 17 * mm

CONTENT_WIDTH = PAGE_WIDTH - PAGE_MARGIN_LEFT - PAGE_MARGIN_RIGHT

# -------------------------
# Color palette
# -------------------------
PRIMARY_COLOR = colors.HexColor("#17365D")
SECONDARY_COLOR = colors.HexColor("#2874A6")
ACCENT_COLOR = colors.HexColor("#16A085")

TEXT_COLOR = colors.HexColor("#273746")
MUTED_COLOR = colors.HexColor("#667085")

LIGHT_BACKGROUND = colors.HexColor("#F2F5F9")
BORDER_COLOR = colors.HexColor("#DCE3EA")

WHITE = colors.white

# -------------------------
# Typography
# -------------------------
FONT_NAME = "Helvetica"
FONT_NAME_BOLD = "Helvetica-Bold"
FONT_NAME_ITALIC = "Helvetica-Oblique"

# -------------------------
# Base styles
# -------------------------
_styles = getSampleStyleSheet()


def create_style(
    name: str,
    font_name: str = FONT_NAME,
    font_size: int = 9,
    leading: int = 13,
    text_color=TEXT_COLOR,
    **kwargs,
) -> ParagraphStyle:
    """Create a reusable Reportlab paragraph style."""

    style_config = {
        "fontName": font_name,
        "fontSize": font_size,
        "leading": leading,
        "textColor": text_color,
    }

    # Allow additional properties to override defaults safely.
    style_config.update(kwargs)

    return ParagraphStyle(
        name=name,
        **kwargs,
    )


# -------------------------
# Resume styles
# -------------------------
STYLES = {
    "name": create_style(
        "ResumeName",
        fontName=FONT_NAME_BOLD,
        fontSize=23,
        leading=27,
        textColor=PRIMARY_COLOR,
        spaceAfter=3,
    ),

    "title": create_style(
        "ResumeTitle",
        fontSize=10,
        leading=14,
        textColor=SECONDARY_COLOR,
        spaceAfter=7,
    ),

    "contact": create_style(
        "ResumeContact",
        fontSize=8,
        leading=11,
        textColor=MUTED_COLOR,
    ),

    "section": create_style(
        "ResumeSection",
        fontName=FONT_NAME_BOLD,
        fontSize=11,
        leading=14,
        textColor=PRIMARY_COLOR,
        spaceBefore=11,
        spaceAfter=6,
        keepWithNext=True,
    ),

    "subheading": create_style(
        "ResumeSubheading",
        fontName=FONT_NAME_BOLD,
        fontSize=9,
        leading=12,
        textColor=TEXT_COLOR,
        spaceBefore=4,
        spaceAfter=2,
        keepWithNext=True,
    ),

    "body": create_style(
        "ResumeBody",
        fontSize=8.5,
        leading=12,
        spaceAfter=4,
    ),

    "bullet": create_style(
        "ResumeBullet",
        fontSize=8,
        leading=11,
        leftIndent=10,
        firstLineIndent=7,
        spaceAfter=2,
    ),

    "muted": create_style(
        "ResumeMuted",
        fontSize=7.5,
        leading=10,
        textColor=MUTED_COLOR,
    ),

    "right": create_style(
        "ResumeRight",
        alignment=TA_RIGHT,
        fontSize=8,
        leading=11,
        textColor=MUTED_COLOR,
    ),

    "small": create_style(
        "ResumeSmall",
        fontSize=7,
        leading=9,
        textColor=MUTED_COLOR,
    ),
}

# -------------------------
# Reusable spacing
# -------------------------
SECTION_SPACING = 5 * mm
ITEM_SPACING = 2 * mm

PARAGRAPH_SPACING = 2 * mm
BULLET_SPACING = 1 * mm
