from pathlib import Path

ENTRY = "'Always be honest,' so at my wedding I rated my mother-in-law's cake 6/10 into the microphone — she scores my marriage every Christmas."


def main() -> None:
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
