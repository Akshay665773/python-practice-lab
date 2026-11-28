"""Decide where a file should go. Pure function: easy to test."""
from pathlib import PurePath


def destination_for(filename: str, extension_map: dict, default: str = "other") -> str:
    """Worked example: choose a folder by file extension (case-insensitive)."""
    ext = PurePath(filename).suffix.lstrip(".").lower()
    return extension_map.get(ext, default)


# TODO: add filename-pattern rules (fnmatch) that win over extension rules
# TODO: add date-based subfolders: <folder>/<yyyy>/<mm>/ from the file's modified time
