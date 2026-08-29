from collections.abc import Iterator
from langchain_community.document_loaders import PyPDFLoader
from docflow.models import Page
from .base import BaseLoader


class PDFLoaderAdapter(BaseLoader):
    MIME_TYPE = "application/pdf"
    OCR_CHAR_THRESHOLD = 10

    def can_handle(self, mime_type: str) -> bool:
        return mime_type == self.MIME_TYPE

    def load(self, file_path: str) -> list[Page]:
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        return [
            Page(
                page_number=index,
                content=document.page_content,
                char_count=len(document.page_content),
            )
            for index, document in enumerate(documents, start=1)
        ]

    def lazy_load(self, file_path: str) -> Iterator[Page]:
        loader = PyPDFLoader(file_path)

        for index, document in enumerate(loader.lazy_load(), start=1):
            yield Page(
                page_number=index,
                content=document.page_content,
                char_count=len(document.page_content),
            )

    def requires_ocr(self, pages: list[Page]) -> bool:
        if not pages:
            return True

        return all(page.char_count < self.OCR_CHAR_THRESHOLD for page in pages)
