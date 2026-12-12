"""Write the houseplant's one-line note to the entry file."""

from pathlib import Path

ENTRY = "It's quite all right — my soil is so dry it's started keeping a diary of the days you walk past."


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    output_path().write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
