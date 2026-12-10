import os
import sys

TEXT = (
    "Make each daily check-in paint one tile of a shared mural, and when your "
    "30 tiles are filled your section mints as a badge, so a skipped day leaves "
    "a visible hole beside your name until a friend's check-in patches it."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()
