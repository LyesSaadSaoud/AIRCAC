"""Create simple sample files for selected AIRCAC labs.

Run from the repository root:
    python utilities/create_sample_files.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


# Lab 9 sample files
for name in ["Draft Notes.txt", "Survey Export.txt", "Meeting Summary.txt"]:
    write_text(ROOT / "labs" / "lab09_batch_rename" / "files_to_rename" / name, f"Sample file: {name}\n")

# Lab 11 sample text documents
write_text(ROOT / "labs" / "lab11_count_keywords" / "documents" / "interview_01.txt", "AI tools can help with research, but verification is essential.\n")
write_text(ROOT / "labs" / "lab11_count_keywords" / "documents" / "meeting_notes_01.txt", "The clinic discussed privacy, reproducibility, and AI-assisted coding.\n")
write_text(ROOT / "labs" / "lab11_count_keywords" / "keywords.txt", "AI\nresearch\nprivacy\nverification\n")

print("Sample files created.")
