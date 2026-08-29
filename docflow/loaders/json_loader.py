from collections.abc import Iterator
from langchain_community.document_loaders import JSONLoader
from docflow.models import Page
from .base import BaseLoader


class JSONLoaderAdapter(BaseLoader):
    MIME_TYPE = "application/json"

    def can_handle(self, mime_type: str) -> bool:
        return mime_type == self.MIME_TYPE

    def load(self, file_path: str) -> list[Page]:
        loader = JSONLoader(
            file_path=file_path,
            jq_schema=".",
            text_content=False,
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
        loader = JSONLoader(
            file_path=file_path,
            jq_schema=".",
            text_content=False,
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
