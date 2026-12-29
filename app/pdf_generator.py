from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)

from app.config import settings
from app.logger import logger
from app.data.resume_data import RESUME_DATA


class PDFGenerator:
    def __init__(self):
        self.output_dir = settings.OUTPUT_DIR
        self.styles = getSampleStyleSheet()
        self._setup_styles()

    def _setup_styles(self):
        navy = HexColor("#17324D")
        dark = HexColor("#202833")
        muted = HexColor("#566372")
        line = HexColor("#CBD5DF")

        self.styles.add(
            ParagraphStyle(
                name="ResumeName",
                fontName="Helvetica-Bold",
                fontSize=21,
                leading=25,
                textColor=navy,
                spaceAfter=3
            )
        )

        self.styles.add(
            ParagraphStyle(
                name="ResumeHeading",
                fontName="Helvetica-Bold",
                fontSize=9.5,
                leading=13,
                textColor=dark,
                spaceAfter=7
            )
        )

        self.styles.add(
            ParagraphStyle(
                name="ResumeBody",
                fontName="Helvetica",
                fontSize=8.8,
                leading=12.4,
                textColor=dark,
                spaceAfter=5
            )
        )

        self.styles.add(
            ParagraphStyle(
                name="ResumeSection",
                fontName="Helvetica-Bold",
                fontSize=10.8,
                leading=14,
                textColor=navy,
                spaceBefore=14,
                spaceAfter=5
            )
        )

        self.styles.add(
            ParagraphStyle(
                name="ResumeContact",
                fontName="Helvetica",
                fontSize=8.5,
                leading=12,
                textColor=muted,
                spaceAfter=2
            )
        )

        self.styles.add(
            ParagraphStyle(
                name="ResumeBullet",
                fontName="Helvetica",
                fontSize=8.5,
                leading=11.8,
                leftIndent=11,
                firstLineIndent=7,
                textColor=dark,
                spaceAfter=3
            )
        )

        self.navy = navy
        self.line = line
        self.muted = muted

    def _add_section(self, story, title):
        story.append(
            Paragraph(
                title.upper(),
                self.styles["ResumeSection"]
            )
        )

        story.append(
            HRFlowable(
                width="100%",
                thickness=0.7,
                color=self.line,
                spaceAfter=6
            )
        )

        story.append(Spacer(1, 3))

    def _add_bullet(self, story, text):
        story.append(
            Paragraph(
                "&#8226;&nbsp; " + text,
                self.styles["ResumeBullet"]
            )
        )

    def generate(self) -> Path:
        filename = settings.PDF_FILENAME

        output_path = self.output_dir / filename

        logger.info("Starting PDF generation")

        try:
            doc = SimpleDocTemplate(
                str(output_path),
                pagesize=A4,
                leftMargin=18 * mm,
                rightMargin=18 * mm,
                topMargin=16 * mm,
                bottomMargin=16 * mm,
                title=RESUME_DATA["name"],
                author=RESUME_DATA["name"]
            )

            story = []

            # Header
            story.append(
                Paragraph(
                    RESUME_DATA["name"],
                    self.styles["ResumeName"]
                )
            )

            story.append(
                Paragraph(
                    RESUME_DATA["title"],
                    self.styles["ResumeHeading"]
                )
            )

            contact = RESUME_DATA["contact"]

            story.append(
                Paragraph(
                    contact["location"],
                    self.styles["ResumeContact"]
                )
            )

            story.append(
                Paragraph(
                    f'Phone: {contact["phone"]} | '
                    f'Email: {contact["email"]}',
                    self.styles["ResumeContact"]
                )
            )

            story.append(
                Paragraph(
                    f'LinkedIn: {contact["linkedin"]} | '
                    f'GitHub: {contact["github"]}',
                    self.styles["ResumeContact"]
                )
            )

            story.append(Spacer(1, 8))

            # Professional summary
            self._add_section(
                story,
                "Professional Summary"
            )

            story.append(
                Paragraph(
                    RESUME_DATA["summary"],
                    self.styles["ResumeBody"]
                )
            )

            # Technical skills
            self._add_section(
                story,
                "Technical Skills"
            )

            for category, technologies in (
                RESUME_DATA["skills"].items()
            ):
                skills = ", ".join(technologies)

                story.append(
                    Paragraph(
                        f"<b>{category}:</b> {skills}",
                        self.styles["ResumeBody"]
                    )
                )

            # Professional experience
            self._add_section(
                story,
                "Professional Experience"
            )

            for job in RESUME_DATA["experience"]:
                story.append(
                    Paragraph(
                        f'<b>{job["company"]}</b>',
                        self.styles["ResumeBody"]
                    )
                )

                story.append(
                    Paragraph(
                        f'{job["position"]} | '
                        f'{job["period"]}',
                        self.styles["ResumeBody"]
                    )
                )

                for item in job["description"]:
                    self._add_bullet(story, item)

            # Education
            self._add_section(
                story,
                "Education"
            )

            for education in RESUME_DATA["education"]:
                story.append(
                    Paragraph(
                        f'<b>{education["degree"]} - '
                        f'{education["field"]}</b>',
                        self.styles["ResumeBody"]
                    )
                )

                story.append(
                    Paragraph(
                        f'{education["institution"]} | '
                        f'{education["period"]}',
                        self.styles["ResumeBody"]
                    )
                )

            # Build PDF
            doc.build(story)

            if not output_path.exists():
                raise FileNotFoundError("PDF file was not created")

            if output_path.stat().st_size == 0:
                raise ValueError("Generated PDF is empty")

            logger.info(
                "PDF generated successfully: %s",
                output_path
            )

            return output_path

        except Exception:
            logger.exception("PDF generation failed")
            raise
