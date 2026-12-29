
from pathlib import Path

from resume_builder.pdf_generator import PDFGenerator


def test_pdf_generation():

    generator = PDFGenerator()

    output_path = generator.generate()

    assert isinstance(output_path, Path)

    assert output_path.exists()

    assert output_path.suffix == ".pdf"

    assert output_path.stat().st_size > 0
