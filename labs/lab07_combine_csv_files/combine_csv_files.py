"""Lab 7: Combine CSV files in a folder."""

from pathlib import Path
import pandas as pd

INPUT_FOLDER = Path("csv_inputs")
OUTPUT = Path("combined_output.csv")


def main() -> None:
    files = sorted(INPUT_FOLDER.glob("*.csv"))
    if not files:
        raise FileNotFoundError(f"No CSV files found in {INPUT_FOLDER}")

    frames = []
    for file in files:
        temp = pd.read_csv(file)
        temp["source_file"] = file.name
        frames.append(temp)
        print(f"Loaded {file.name}: {len(temp)} rows")

    combined = pd.concat(frames, ignore_index=True)
    combined.to_csv(OUTPUT, index=False)

    print(f"Combined {len(files)} files and {len(combined)} rows.")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
