import sys

from app.config import settings
from app.logger import logger
from app.pdf_generator import PDFGenerator


def main():
    logger.info("=" * 50)
    logger.info("%s started", settings.APP_NAME)
    logger.info("Environment: %s", settings.APP_ENV)

    try:
        generator = PDFGenerator()
        output_path = generator.generate()

        logger.info(
            "Resume generation completed: %s",
            output_path
        )

        print("\nResume generated successfully!")
        print(f"Output: {output_path.resolve()}")

        return 0

    except Exception:
        logger.exception("Application execution failed")

        print("\nResume generation failed.")
        print("Check logs/resume_builder.log for details.")

        return 1

    finally:
        logger.info("%s execution finished", settings.APP_NAME)


if __name__ == "__main__":
    sys.exit(main())
