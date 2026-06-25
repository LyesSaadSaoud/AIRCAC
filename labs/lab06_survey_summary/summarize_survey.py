"""Lab 6: Clean and summarize survey data."""

from pathlib import Path
import pandas as pd

INPUT = Path("survey_responses.csv")
BY_DEPARTMENT = Path("survey_summary_by_department.csv")
BY_AI_USE = Path("survey_summary_by_ai_use.csv")


def main() -> None:
    df = pd.read_csv(INPUT)

    for col in ["participant_id", "department", "uses_ai", "comments"]:
        df[col] = df[col].fillna("").astype(str).str.strip()

    df["uses_ai"] = df["uses_ai"].str.title()
    df["satisfaction"] = pd.to_numeric(df["satisfaction"], errors="coerce")

    by_department = (
        df.groupby("department", dropna=False)
        .agg(
            response_count=("participant_id", "count"),
            average_satisfaction=("satisfaction", "mean"),
            missing_satisfaction=("satisfaction", lambda s: s.isna().sum()),
        )
        .reset_index()
    )

    by_ai_use = (
        df.groupby("uses_ai", dropna=False)
        .agg(response_count=("participant_id", "count"), average_satisfaction=("satisfaction", "mean"))
        .reset_index()
    )

    by_department.to_csv(BY_DEPARTMENT, index=False)
    by_ai_use.to_csv(BY_AI_USE, index=False)

    print(f"Read {len(df)} survey rows.")
    print(f"Saved {BY_DEPARTMENT}")
    print(f"Saved {BY_AI_USE}")


if __name__ == "__main__":
    main()
