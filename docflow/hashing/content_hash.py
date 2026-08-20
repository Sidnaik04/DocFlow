import hashlib

CHUNK_SIZE = 1024 * 1024  # 1 MB


def compute_content_hash(file_path: str) -> str:
    """
    Compute SHA256 hash of a file.

    The file is read in chunks so that hashing does not require
    loading the entire file into memory.
    """

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(CHUNK_SIZE):
            sha256.update(chunk)

    return sha256.hexdigest()
