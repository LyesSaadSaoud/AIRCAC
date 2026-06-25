"""Lab 11: Count keywords across text documents."""

from pathlib import Path
import csv
import re

DOCUMENT_FOLDER = Path("documents")
KEYWORDS_FILE = Path("keywords.txt")
OUTPUT = Path("keyword_counts.csv")


def count_keyword(text: str, keyword: str) -> int:
    pattern = re.compile(r"\b" + re.escape(keyword) + r"\b", flags=re.IGNORECASE)
    return len(pattern.findall(text))


def main() -> None:
    keywords = [line.strip() for line in KEYWORDS_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = []

    for doc_path in sorted(DOCUMENT_FOLDER.glob("*.txt")):
        text = doc_path.read_text(encoding="utf-8", errors="replace")
        for keyword in keywords:
            rows.append({"file": doc_path.name, "keyword": keyword, "count": count_keyword(text, keyword)})

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", "keyword", "count"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved keyword counts to {OUTPUT}")


if __name__ == "__main__":
    main()
