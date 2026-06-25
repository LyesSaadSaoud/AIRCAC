# Lab 10: Extracting Text from PDFs

## Goal

Extract text from PDFs in a folder and log the number of characters extracted from each page.

## How to run

```bash
python extract_text_from_pdfs.py
```

## Verification

Inspect pdf_extraction_log.csv. For at least one PDF, compare extracted text against the original PDF page.

## Copilot prompt to adapt

```text
Write a Python script using pypdf that reads PDFs from a pdfs folder, extracts page text to text_outputs, and writes a CSV log with file, page, and character count.
```
