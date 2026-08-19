from enum import Enum

class SourceType(str, Enum):
    UPLOAD = "upload"
    URL = "url"
    
class ProcessingStatus(str, Enum):
    QUEUED = "queued"
    PROCESSING = "processing"
    DONE = "done"
    FAILED = "failed"
    
class ErrorCode(str, Enum):
    SIZE_EXCEEDED = "SIZE_EXCEEDED"
    EMPTY_FILE = "EMPTY_FILE"
    UNSUPPORTED_FORMAT = "UNSUPPORTED_FORMAT"
    MIME_MISMATCH = "MIME_MISMATCH"
    CORRUPT_FILE = "CORRUPT_FILE"

    EMPTY_CONTENT = "EMPTY_CONTENT"
    PASSWORD_PROTECTED = "PASSWORD_PROTECTED"
    ENCODING_ERROR = "ENCODING_ERROR"
    OCR_FAILURE = "OCR_FAILURE"
    LOADER_ERROR = "LOADER_ERROR"
    TIMEOUT = "TIMEOUT"