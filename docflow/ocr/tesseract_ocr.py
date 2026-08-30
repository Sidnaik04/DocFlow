from pathlib import Path
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from docflow.models import Page


def ocr_image(
    file_path: str,
) -> list[Page]:
    """
    Run Tesseract OCR on an image file.
    """
    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)

    return [
        Page(
            page_number=1,
            content=text,
            char_count=len(text),
        )
    ]


def ocr_pdf(
    file_path: str,
) -> list[Page]:
    """
    Render a PDF page-by-page and run Tesseract OCR
    on each rendered page.
    """
    images = convert_from_path(file_path)
    pages: list[Page] = []

    for page_number, image in enumerate(
        images,
        start=1,
    ):
        text = pytesseract.image_to_string(image)
        pages.append(
            Page(
                page_number=page_number,
                content=text,
                char_count=len(text),
            )
        )

    return pages
