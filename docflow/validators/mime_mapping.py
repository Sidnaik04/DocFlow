EXTENSION_TO_MIME: dict[str, set[str]] = {
    ".pdf": {
        "application/pdf",
    },
    ".docx": {
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    },
    ".pptx": {
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    },
    ".csv": {
        "text/csv",
        "text/plain",
        "application/csv",
    },
    ".xlsx": {
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    },
    ".txt": {
        "text/plain",
    },
    ".md": {
        "text/markdown",
        "text/plain",
    },
    ".html": {
        "text/html",
        "application/xhtml+xml",
    },
    ".json": {
        "application/json",
        "text/json",
    },
    ".xml": {
        "application/xml",
        "text/xml",
    },
    ".png": {
        "image/png",
    },
    ".jpg": {
        "image/jpeg",
    },
    ".jpeg": {
        "image/jpeg",
    },
    ".avif": {
        "image/avif",
    },
}
