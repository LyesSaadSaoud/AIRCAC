"""Lab 10: Extract text from PDFs and log extraction quality."""

from pathlib import Path
import csv
from pypdf import PdfReader

PDF_FOLDER = Path("pdfs")
TEXT_OUTPUT = Path("text_outputs")
LOG_FILE = Path("pdf_extraction_log.csv")


def main() -> None:
    PDF_FOLDER.mkdir(exist_ok=True)
    TEXT_OUTPUT.mkdir(exist_ok=True)
    rows = []

    pdf_files = sorted(PDF_FOLDER.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {PDF_FOLDER}. Add PDFs and run again.")

    for pdf_path in pdf_files:
        try:
            reader = PdfReader(str(pdf_path))
            full_text = []
            for page_index, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                full_text.append(f"\n--- Page {page_index} ---\n{text}")
                rows.append({
                    "file": pdf_path.name,
                    "page": page_index,
                    "characters": len(text),
                    "status": "OK" if text.strip() else "EMPTY_OR_SCANNED",
                })
            (TEXT_OUTPUT / f"{pdf_path.stem}.txt").write_text("\n".join(full_text), encoding="utf-8")
        except Exception as exc:
            rows.append({"file": pdf_path.name, "page": "ERROR", "characters": 0, "status": str(exc)})

    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", "page", "characters", "status"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Processed {len(pdf_files)} PDF files. Log saved to {LOG_FILE}")


if __name__ == "__main__":
    main()
