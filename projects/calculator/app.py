"""Thin CLI layer. All real logic is in src/calculator.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from calculator import evaluate  # noqa: E402


def main() -> None:
    print("Simple calculator. Type 'q' to quit. Example: 12 + 3")
    while True:
        text = input("> ").strip()
        if text.lower() == "q":
            break
        try:
            print(evaluate(text))
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
