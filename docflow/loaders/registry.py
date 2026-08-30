from .base import BaseLoader
from .csv_loader import CSVLoaderAdapter
from .docx_loader import DocxLoaderAdapter
from .html_loader import HTMLLoaderAdapter
from .json_loader import JSONLoaderAdapter
from .markdown_loader import MarkdownLoaderAdapter
from .pdf_loader import PDFLoaderAdapter
from .pptx_loader import PptxLoaderAdapter
from .text_loader import TextLoaderAdapter
from .xlsx_loader import XLSXLoaderAdapter
from .xml_loader import XMLLoaderAdapter
from .image_loader import ImageLoaderAdapter

LOADER_REGISTRY: dict[str, BaseLoader] = {
    "application/pdf": PDFLoaderAdapter(),
    (
        "application/" "vnd.openxmlformats-officedocument.wordprocessingml.document"
    ): DocxLoaderAdapter(),
    (
        "application/" "vnd.openxmlformats-officedocument.presentationml.presentation"
    ): PptxLoaderAdapter(),
    "text/csv": CSVLoaderAdapter(),
    "application/csv": CSVLoaderAdapter(),
    (
        "application/" "vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    ): XLSXLoaderAdapter(),
    "text/plain": TextLoaderAdapter(),
    "text/markdown": MarkdownLoaderAdapter(),
    "text/html": HTMLLoaderAdapter(),
    "application/xhtml+xml": HTMLLoaderAdapter(),
    "application/json": JSONLoaderAdapter(),
    "application/xml": XMLLoaderAdapter(),
    "text/xml": XMLLoaderAdapter(),
    
    "image/png": ImageLoaderAdapter(),
    "image/jpeg": ImageLoaderAdapter(),
    "image/avif": ImageLoaderAdapter(),
}


def get_loader(mime_type: str) -> BaseLoader:
    loader = LOADER_REGISTRY.get(mime_type)

    if loader is None:
        raise ValueError(f"No loader registered for MIME type: {mime_type}")

    return loader
