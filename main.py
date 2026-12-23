from pathlib import Path

SPEED_WORD = "Archaeological."
FOLLOW_UP_NOTE = "My video call just fossilized mid-sentence again."
ENTRY_TEXT = " ".join((SPEED_WORD, FOLLOW_UP_NOTE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
