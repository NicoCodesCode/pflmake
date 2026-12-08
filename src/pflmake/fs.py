from pathlib import Path


def list_sorted_directory(directory: Path) -> list[Path]:
    return sorted(p for p in directory.iterdir())
