# Lab 5: Cleaning a Messy Faculty Roster

## Goal

Clean a CSV roster by trimming spaces, standardizing names, emails, and departments, and dropping blank rows.

## How to run

```bash
python clean_roster.py
```

## Verification

Open faculty_clean.csv and compare several rows against faculty_messy.csv. Confirm that blank rows were removed and departments are standardized.

## Copilot prompt to adapt

```text
Write a pandas script that reads faculty_messy.csv, trims text columns, title-cases names, lowercases emails, standardizes departments, drops blank name/email rows, and saves faculty_clean.csv.
```
