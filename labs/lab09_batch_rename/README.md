# Lab 9: Batch Renaming Research Files

## Goal

Preview and safely rename files while writing a log.

## How to run

```bash
python safe_batch_rename.py --dry-run
python safe_batch_rename.py --apply
```

## Verification

First run dry-run and inspect rename_preview.csv. Only run --apply after confirming every proposed new name is correct.

## Copilot prompt to adapt

```text
Write a safe Python script that previews file renaming in files_to_rename, writes a CSV log, and only renames files if I pass an --apply option.
```
