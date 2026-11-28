"""Create dummy files for demos. Never run this against real folders."""
from pathlib import Path

NAMES = ["report.pdf", "notes.DOCX", "sales.csv", "photo.JPG", "mystery.xyz", "report.pdf"]


def make(target: Path) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(NAMES):
        (target / (f"{i}_" + name)).write_text("dummy")


if __name__ == "__main__":
    make(Path("sample_incoming"))
