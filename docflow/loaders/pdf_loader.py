from collections.abc import Iterator

from langchain_community.document_loaders import PyPDFLoader

from docflow.models import Page
from docflow.ocr import ocr_pdf

from .base import BaseLoader


class PDFLoaderAdapter(BaseLoader):
    MIME_TYPE = "application/pdf"

    OCR_CHAR_THRESHOLD = 10

    def can_handle(self, mime_type: str) -> bool:
        return mime_type == self.MIME_TYPE

    def load(self, file_path: str) -> list[Page]:
        pages = self._native_load(file_path)

        if self.requires_ocr(pages):
            return ocr_pdf(file_path)

        return pages

    def lazy_load(self, file_path: str) -> Iterator[Page]:
        pages = self._native_load(file_path)

        if self.requires_ocr(pages):
            yield from ocr_pdf(file_path)
            return

        yield from pages

    def requires_ocr(self, pages: list[Page]) -> bool:
        if not pages:
            return True

        return all(page.char_count < self.OCR_CHAR_THRESHOLD for page in pages)

    def _native_load(
        self,
        file_path: str,
    ) -> list[Page]:
        loader = PyPDFLoader(file_path)

        documents = loader.load()

        return [
            Page(
                page_number=index,
                content=document.page_content,
                char_count=len(document.page_content),
            )
            for index, document in enumerate(
                documents,
                start=1,
            )
        ]
