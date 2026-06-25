"""Lab 5: Clean a messy faculty roster CSV."""

from pathlib import Path
import pandas as pd

INPUT = Path("faculty_messy.csv")
OUTPUT = Path("faculty_clean.csv")
REQUIRED_COLUMNS = ["name", "email", "department", "years_at_csu"]


def normalize_spaces(value: str) -> str:
    """Strip outer spaces and collapse repeated internal spaces."""
    return " ".join(str(value).strip().split())


def main() -> None:
    if not INPUT.exists():
        raise FileNotFoundError(f"Missing input file: {INPUT}")

    df = pd.read_csv(INPUT)
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    rows_before = len(df)

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna("").map(normalize_spaces)

    df["name"] = df["name"].str.title()
    df["email"] = df["email"].str.lower()

    department_map = {
        "eng": "Engineering",
        "engineering": "Engineering",
        "business": "Business",
        "education": "Education",
    }
    df["department"] = df["department"].str.lower().map(department_map).fillna(df["department"])

    df = df.replace("", pd.NA).dropna(subset=["name", "email"])
    df.to_csv(OUTPUT, index=False)

    print(f"Rows before cleaning: {rows_before}")
    print(f"Rows after cleaning: {len(df)}")
    print(f"Saved clean file: {OUTPUT}")


if __name__ == "__main__":
    main()
