
import pymupdf


def extract_resume_text(file_path: str) -> str:
    """Extract text from a PDF resume."""

    try:
        with pymupdf.open(file_path) as document:
            extracted_text = ""

            for page in document:
                extracted_text += page.get_text() + "\n"

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found. The PDF may be scanned."
            )

        return extracted_text.strip()

    except Exception as error:
        raise ValueError(
            f"Could not read resume PDF: {error}"
        ) from error
