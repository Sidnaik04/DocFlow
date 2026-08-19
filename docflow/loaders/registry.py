from .base import BaseLoader
from .text_loader import TextLoaderAdapter

LOADER_REGISTRY: dict[str, BaseLoader] = {
    TextLoaderAdapter.MIME_TYPE: TextLoaderAdapter(),
}


def get_loader(mime_type: str) -> BaseLoader:
    """
    Return the loader registered for a MIME type.

    Raises:
        ValueError: If no loader is registered for the MIME type.
    """

    loader = LOADER_REGISTRY.get(mime_type)

    if loader is None:
        raise ValueError(f"No loader registered for MIME type: {mime_type}")

    return loader
