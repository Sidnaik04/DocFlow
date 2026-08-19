from datetime import datetime, timezone
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator

from .enums import ErrorCode, ProcessingStatus, SourceType

class Page(BaseModel):
    """
    A normalized page/section of an ingested document.
    """
    model_config = ConfigDict(extra="forbid")

    page_number: int = Field(ge=1)
    content: str
    char_count: int = Field(ge=0)
    
    @field_validator("char_count")
    @classmethod
    def validate_char_count(cls, value: int, info):
        content = info.data.get("content")

        if content is not None and value != len(content):
            raise ValueError(
                "char_count must match the length of content"
            )

        return value
    


class Document(BaseModel):
    """
    Canonical document object flowing through the ingestion pipeline.
    """

    model_config = ConfigDict(extra="forbid")

    document_id: UUID = Field(default_factory=uuid4)

    content_hash: str = Field(
        min_length=64,
        max_length=64,
    )
    
    source_type: SourceType
    source_ref: str = Field(min_length=1)

    file_type: str = Field(min_length=1)

    page_content: list[Page] = Field(default_factory=list)

    metadata: dict = Field(default_factory=dict)

    processing_status: ProcessingStatus = ProcessingStatus.QUEUED

    error_reason: ErrorCode | None = None

    ocr_used: bool = False

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )