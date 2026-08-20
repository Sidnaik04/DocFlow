from pathlib import Path

from docflow.config import settings
from docflow.models import ErrorCode

from .mime_mapping import EXTENSION_TO_MIME


class FileValidationError(Exception):
    """
    Raised when a file fails pre-processing validation.
    """

    def __init__(
        self,
        error_code: ErrorCode,
        message: str,
    ) -> None:
        self.error_code = error_code
        self.message = message

        super().__init__(message)


def validate_file(file_path: str) -> None:
    """
    Validate basic file properties before processing.

    Checks:
    - file exists
    - file is not empty
    - file size is within configured limit
    - extension is supported
    """

    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileValidationError(
            ErrorCode.CORRUPT_FILE,
            f"File cannot be opened: {file_path}",
        )

    try:
        file_size = path.stat().st_size
    except OSError as exc:
        raise FileValidationError(
            ErrorCode.CORRUPT_FILE,
            f"Unable to access file: {file_path}",
        ) from exc

    if file_size == 0:
        raise FileValidationError(
            ErrorCode.EMPTY_FILE,
            f"File is empty: {file_path}",
        )

    max_size_bytes = settings.max_file_size_mb * 1024 * 1024

    if file_size > max_size_bytes:
        raise FileValidationError(
            ErrorCode.SIZE_EXCEEDED,
            (
                f"File size ({file_size} bytes) exceeds "
                f"maximum allowed size ({max_size_bytes} bytes)"
            ),
        )

    extension = path.suffix.lower()

    if extension not in settings.allowed_extensions:
        raise FileValidationError(
            ErrorCode.UNSUPPORTED_FORMAT,
            f"Unsupported file extension: {extension}",
        )


def validate_mime_matches_extension(
    file_path: str,
    detected_mime: str,
) -> None:
    """
    Validate that the detected MIME type is compatible with
    the file extension.
    """

    extension = Path(file_path).suffix.lower()

    expected_mimes = EXTENSION_TO_MIME.get(extension)

    if expected_mimes is None:
        raise FileValidationError(
            ErrorCode.UNSUPPORTED_FORMAT,
            f"No MIME mapping for extension: {extension}",
        )

    if detected_mime not in expected_mimes:
        raise FileValidationError(
            ErrorCode.MIME_MISMATCH,
            (f"MIME type '{detected_mime}' does not match " f"extension '{extension}'"),
        )
