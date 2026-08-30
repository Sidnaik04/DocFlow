from collections.abc import Iterator
from docflow.models import Page
from docflow.ocr import ocr_image
from .base import BaseLoader


class ImageLoaderAdapter(BaseLoader):
    MIME_TYPES = {
        "image/png",
        "image/jpeg",
        "image/avif",
    }

    def can_handle(self, mime_type: str) -> bool:
        return mime_type in self.MIME_TYPES

    def load(self, file_path: str) -> list[Page]:
        return ocr_image(file_path)

    def lazy_load(self, file_path: str) -> Iterator[Page]:
        for page in ocr_image(file_path):
            yield page

    def requires_ocr(self, pages: list[Page]) -> bool:
        return True
