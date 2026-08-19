from collections.abc import Iterator
from langchain_community.document_loaders import TextLoader
from docflow.models import Page
from .base import BaseLoader


class TextLoaderAdapter(BaseLoader):
    """
    Adapter around LangChain's TextLoader.

    Converts LangChain documents into DocFlow Page objects.
    """

    MIME_TYPE = "text/plain"

    def can_handle(self, mime_type: str) -> bool:
        return mime_type == self.MIME_TYPE

    def load(self, file_path: str) -> list[Page]:
        loader = TextLoader(
            file_path,
            encoding="utf-8",
        )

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
        loader = TextLoader(
            file_path,
            encoding="utf-8",
        )

        for index, document in enumerate(
            loader.lazy_load(),
            start=1,
        ):
            yield Page(
                page_number=index,
                content=document.page_content,
                char_count=len(document.page_content),
            )

    def requires_ocr(self, pages: list[Page]) -> bool:
        return False
