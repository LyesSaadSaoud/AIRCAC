"""Lab 15: Organize transcript text files into a CSV inventory.

This lab intentionally works with text transcripts. It does not send audio to an external transcription service.
"""

from pathlib import Path
import csv
import re

TRANSCRIPTS = Path("transcripts")
OUTPUT = Path("transcript_inventory.csv")


def count_words(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))


def main() -> None:
    TRANSCRIPTS.mkdir(exist_ok=True)
    rows = []

    for path in sorted(TRANSCRIPTS.glob("*.txt")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rows.append({
            "file": path.name,
            "word_count": count_words(text),
            "character_count": len(text),
            "preview": text[:160].replace("\n", " "),
        })

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", "word_count", "character_count", "preview"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved transcript inventory to {OUTPUT}")


if __name__ == "__main__":
    main()
