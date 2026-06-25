# Lab 7: Combining Multiple CSV Files

## Goal

Combine several CSV files from one folder into a single output file while preserving the source filename.

## How to run

```bash
python combine_csv_files.py
```

## Verification

Open combined_output.csv and confirm that rows from all input files are present and source_file is correct.

## Copilot prompt to adapt

```text
Write a pandas script that reads every CSV in csv_inputs, adds a source_file column, combines the files, and saves combined_output.csv.
```
