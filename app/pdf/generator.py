from pathlib import Path

from app.config import settings
from app.logger import logger
from app.models.resume import Resume
from app.pdf.document import ResumeDocument

from app.pdf.sections.header import render_header
from app.pdf.sections.profile import (
    render_summary,
    render_achievements,
    render_strengths,
)
from app.pdf.sections.skills import (
    render_skills,
    render_technical_highlights,
)
from app.pdf.sections.experience import render_experience
from app.pdf.sections.projects import render_projects
from app.pdf.sections.credentials import (
    render_education,
    render_certifications,
    render_languages,
    render_publications,
    render_open_source,
    render_awards,
    render_additional_information,
)


def build_resume_story(resume: Resume) -> list:
    """Assemble all resume sections into a ReportLab story."""

    story = []

    sections = [
        render_header,
        render_summary,
        render_achievements,
        render_strengths,
        render_skills,
        render_technical_highlights,
        render_experience,
        render_projects,
        render_education,
        render_certifications,
        render_languages,
        render_publications,
        render_open_source,
        render_awards,
        render_additional_information,
    ]

    for section_renderer in sections:
        section_content = section_renderer(resume)

        if not section_content:
            continue

        for element in section_content:
            if isinstance(element, list):
                story.extend(element)
            else:
                story.append(element)

    return story


def generate_resume_pdf(
    resume: Resume | dict,
    output_path: str | Path | None = None,
) -> Path:
    """
    Generate a professional PDF resume.

    Args:
        resume: Validated Resume model or resume dictionary.
        output_path: Optional custom PDF output path.

    Returns:
        Path to the generated PDF.
    """

    try:
        # Convert dictionary input into a validated model.
        if isinstance(resume, dict):
            resume = Resume.model_validate(resume)

        if not isinstance(resume, Resume):
            raise TypeError(
                "resume must be a Resume instance or dictionary."
            )

        # Resolve output path.
        if output_path is None:
            output_path = (
                settings.OUTPUT_DIR / settings.PDF_FILENAME
            )

        output_path = Path(output_path).expanduser().resolve()

        # Create output directory.
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Build document.
        document = ResumeDocument(output_path)

        document.set_resume_name(resume.name)

        # Assemble resume sections.
        story = build_resume_story(resume)

        if not story:
            raise ValueError(
                "Cannot generate a PDF with empty resume content."
            )

        # Generate PDF.
        document.build(story)

        if not output_path.exists():
            raise RuntimeError(
                "PDF generation completed but output file was not found."
            )

        if output_path.stat().st_size == 0:
            raise RuntimeError(
                "Generated PDF is empty."
            )

        logger.info(
            "Resume PDF generated successfully | name=%s | path=%s | size=%s bytes",
            resume.name,
            output_path,
            output_path.stat().st_size,
        )

        return output_path

    except Exception:
        logger.exception("Resume PDF generation failed.")
        raise
