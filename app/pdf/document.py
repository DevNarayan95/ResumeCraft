from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    Paragraph,
)

from app.config import settings
from app.pdf.styles import (
    PAGE_SIZE,
    PAGE_MARGIN_LEFT,
    PAGE_MARGIN_RIGHT,
    PAGE_MARGIN_TOP,
    PAGE_MARGIN_BOTTOM,
    PRIMARY_COLOR,
    MUTED_COLOR,
    FONT_NAME_BOLD,
    FONT_NAME,
)


class ResumeDocument(BaseDocTemplate):
    """Custom PDF document with reusable headers and footers."""

    def __init__(self, filename: str | Path):
        super().__init__(
            str(filename),
            pagesize=PAGE_SIZE,
            leftMargin=PAGE_MARGIN_LEFT,
            rightMargin=PAGE_MARGIN_RIGHT,
            topMargin=PAGE_MARGIN_TOP,
            bottomMargin=PAGE_MARGIN_BOTTOM,
            title=f"{settings.APP_NAME} - Professional Resume",
            author=settings.PDF_AUTHOR,
            subject="Professional Resume",
            creator=settings.APP_NAME,
            pageCompression=1,
        )

        self.resume_name = ""

        frame = Frame(
            PAGE_MARGIN_LEFT,
            PAGE_MARGIN_BOTTOM,
            self.width,
            self.height,
            id="resume_frame",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )

        template = PageTemplate(
            id="resume_template",
            frames=[frame],
            onPage=self._draw_page,
        )

        self.addPageTemplates([template])

    def set_resume_name(self, name: str) -> None:
        """Set the resume owner's name for page headers."""
        self.resume_name = name.strip()

    def _draw_page(self, canvas, document) -> None:
        """Draw page header and footer."""
        canvas.saveState()

        page_width, page_height = PAGE_SIZE

        # Header
        if document.page > 1 and self.resume_name:
            canvas.setFont(FONT_NAME_BOLD, 8)
            canvas.setFillColor(PRIMARY_COLOR)

            canvas.drawString(
                PAGE_MARGIN_LEFT,
                page_height - 9 * mm,
                self.resume_name,
            )

            canvas.setStrokeColor(colors.HexColor("#DCE3EA"))
            canvas.setLineWidth(0.5)

            canvas.line(
                PAGE_MARGIN_LEFT,
                page_height - 11 * mm,
                page_width - PAGE_MARGIN_RIGHT,
                page_height - 11 * mm,
            )

        # Footer
        canvas.setStrokeColor(colors.HexColor("#DCE3EA"))
        canvas.setLineWidth(0.5)

        canvas.line(
            PAGE_MARGIN_LEFT,
            11 * mm,
            page_width - PAGE_MARGIN_RIGHT,
            11 * mm,
        )

        footer_style = ParagraphStyle(
            name="ResumeFooter",
            fontName=FONT_NAME,
            fontSize=7,
            leading=9,
            textColor=MUTED_COLOR,
            alignment=TA_RIGHT,
        )

        footer = Paragraph(
            f"Page {document.page}",
            footer_style,
        )

        footer.wrapOn(
            canvas,
            self.width,
            10 * mm,
        )

        footer.drawOn(
            canvas,
            page_width - PAGE_MARGIN_RIGHT - 25 * mm,
            5 * mm,
        )

        canvas.restoreState()
