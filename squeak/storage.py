"""Shared defaults for Sniff data output."""

from pathlib import Path


_documents = Path.home() / "Documents"
_legacy = _documents / "Squeak Data"
DEFAULT_DATA_DIR = _legacy if _legacy.is_dir() else _documents / "Sniff Data"
