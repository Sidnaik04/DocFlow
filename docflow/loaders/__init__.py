from .base import BaseLoader
from .registry import LOADER_REGISTRY, get_loader
from .text_loader import TextLoaderAdapter

__all__ = [
    "BaseLoader",
    "LOADER_REGISTRY",
    "get_loader",
    "TextLoaderAdapter",
]
