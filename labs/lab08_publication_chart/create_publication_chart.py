"""Lab 8: Create a clean publication-style chart from CSV data."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

INPUT = Path("chart_data.csv")
OUTPUT = Path("publications_by_department.png")


def main() -> None:
    df = pd.read_csv(INPUT)
    df["year"] = pd.to_numeric(df["year"], errors="raise")
    df["publications"] = pd.to_numeric(df["publications"], errors="raise")

    fig, ax = plt.subplots(figsize=(8, 5))
    for department, group in df.groupby("department"):
        group = group.sort_values("year")
        ax.plot(group["year"], group["publications"], marker="o", label=department)

    ax.set_title("Publications by Department")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Publications")
    ax.legend(title="Department")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUTPUT, dpi=300)

    print(f"Saved chart: {OUTPUT}")


if __name__ == "__main__":
    main()
