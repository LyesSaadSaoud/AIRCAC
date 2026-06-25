"""Lab 9: Safely preview and perform batch file renaming.

Dry run:
    python safe_batch_rename.py --dry-run
Apply after verification:
    python safe_batch_rename.py --apply
"""

from pathlib import Path
import argparse
import csv

FOLDER = Path("files_to_rename")
PREVIEW_LOG = Path("rename_preview.csv")
APPLY_LOG = Path("rename_log.csv")


def build_new_name(index: int, path: Path) -> str:
    return f"research_file_{index:03d}{path.suffix.lower()}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview or apply safe batch renaming.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--dry-run", action="store_true", help="Preview changes without renaming files.")
    group.add_argument("--apply", action="store_true", help="Apply renaming after preview verification.")
    args = parser.parse_args()

    FOLDER.mkdir(exist_ok=True)
    files = [p for p in sorted(FOLDER.iterdir()) if p.is_file()]
    rows = []

    for i, path in enumerate(files, start=1):
        new_name = build_new_name(i, path)
        new_path = path.with_name(new_name)
        rows.append([path.name, new_name])
        print(f"{path.name} -> {new_name}")
        if args.apply:
            path.rename(new_path)

    log_path = APPLY_LOG if args.apply else PREVIEW_LOG
    with open(log_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["old_name", "new_name"])
        writer.writerows(rows)

    action = "Renamed" if args.apply else "Previewed"
    print(f"{action} {len(rows)} files. Log saved to {log_path}")


if __name__ == "__main__":
    main()
