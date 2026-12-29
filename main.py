import sys

from app.config import settings
from app.logger import logger
from app.data.resume_data import RESUME_DATA
from app.pdf.generator import generate_resume_pdf


def main() -> int:
    """Application entry point."""

    try:
        logger.info("%s application started.", settings.APP_NAME)

        output_path = generate_resume_pdf(RESUME_DATA)

        print("\nResume PDF generated successfully!")
        print(f"Output: {output_path}")

        logger.info("Application completed successfully.")

        return 0

    except Exception:
        logger.exception("Application execution failed")

        print("\nFailed to generate resume PDF. check the application logs.")

        return 1


if __name__ == "__main__":
    sys.exit(main())
