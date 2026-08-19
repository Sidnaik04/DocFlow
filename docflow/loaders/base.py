from abc import ABC, abstractmethod
from collections.abc import Iterator

from docflow.models import Page


class BaseLoader(ABC):
    """
    Common interface for every document loader.

    Each concrete loader must implement the same contract so that
    the ingestion pipeline does not need file-type-specific branching.
    """

    @abstractmethod
    def can_handle(self, mime_type: str) -> bool:
        """
        Return True if this loader can process the supplied MIME type.
        """
        raise NotImplementedError

    @abstractmethod
    def load(self, file_path: str) -> list[Page]:
        """
        Eagerly load a document into a list of pages.
        """
        raise NotImplementedError

    @abstractmethod
    def lazy_load(self, file_path: str) -> Iterator[Page]:
        """
        Lazily load pages from a document.
        """
        raise NotImplementedError

    @abstractmethod
    def requires_ocr(self, pages: list[Page]) -> bool:
        """
        Determine whether OCR fallback is required.
        """
        raise NotImplementedError
