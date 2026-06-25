"""Lab 16: Safe final-project template for AI-assisted coding.

Replace the TODO section with project-specific logic after you have tested it on small sample files.
"""

from pathlib import Path
from datetime import datetime
import csv

INPUT = Path("input_data")
OUTPUT = Path("outputs")
LOG = OUTPUT / "project_log.csv"


def log_action(rows: list[dict], action: str, detail: str, status: str = "OK") -> None:
    rows.append({
        "time": datetime.now().isoformat(timespec="seconds"),
        "action": action,
        "detail": detail,
        "status": status,
    })


def main() -> None:
    INPUT.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)
    rows: list[dict] = []

    log_action(rows, "start", "Final project template started")
    files = sorted(p for p in INPUT.iterdir() if p.is_file())
    log_action(rows, "input_check", f"Found {len(files)} input files")

    # TODO: Add one small verified project step here.
    # Example: read one CSV, clean one column, save one output file.
    # Keep the original input file unchanged.

    log_action(rows, "finish", "Template completed. Add project-specific logic after testing.")

    with open(LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["time", "action", "detail", "status"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Project log saved to {LOG}")


if __name__ == "__main__":
    main()
