"""One-line excuse for needing one more dependency."""
import os

LINE = (
    "I only need left-pad-is-odd to check one number; its 14 transitive "
    "dependencies are just there for emotional support and one very "
    "confident README."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
