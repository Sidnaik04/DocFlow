import magic


def detect_mime_type(file_path: str) -> str:
    """
    Detect MIME type using file magic bytes.

    The filename extension is not used for detection.
    """

    mime = magic.from_file(file_path, mime=True)

    if not mime:
        raise ValueError(f"Unable to detect MIME type for: {file_path}")

    return mime
