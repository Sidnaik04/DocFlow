from .base import BaseLoader
from .csv_loader import CSVLoaderAdapter
from .docx_loader import DocxLoaderAdapter
from .html_loader import HTMLLoaderAdapter
from .json_loader import JSONLoaderAdapter
from .markdown_loader import MarkdownLoaderAdapter
from .pdf_loader import PDFLoaderAdapter
from .pptx_loader import PptxLoaderAdapter
from .registry import LOADER_REGISTRY, get_loader
from .text_loader import TextLoaderAdapter
from .xlsx_loader import XLSXLoaderAdapter
from .xml_loader import XMLLoaderAdapter
from .image_loader import ImageLoaderAdapter

__all__ = [
    "BaseLoader",
    "CSVLoaderAdapter",
    "DocxLoaderAdapter",
    "HTMLLoaderAdapter",
    "JSONLoaderAdapter",
    "LOADER_REGISTRY",
    "MarkdownLoaderAdapter",
    "PDFLoaderAdapter",
    "PptxLoaderAdapter",
    "TextLoaderAdapter",
    "XLSXLoaderAdapter",
    "XMLLoaderAdapter",
    "get_loader",
    "ImageLoaderAdapter",
]
