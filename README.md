# AIRCAC AI-Assisted Coding and Research Automation Code Package

This repository contains the runnable Python code, sample datasets, prompts, and verification notes for the **AI-Assisted Coding and Research Automation Handbook** prepared for the Artificial Intelligence Research and Creative Activities Clinic (AIRCAC), Chicago State University.

The code is designed for beginners using **Visual Studio Code**, **GitHub Copilot**, and **Python**. Each lab is intentionally small, readable, and safe by default. Most scripts write outputs to a new file or folder and avoid modifying original data unless the lab explicitly teaches a controlled file operation.

## Repository structure

```text
AIRCAC_GitHub_Code_Package/
├── README.md
├── requirements.txt
├── .gitignore
├── docs/
│   ├── SETUP.md
│   ├── SAFETY_AND_VERIFICATION.md
│   ├── PROMPT_LIBRARY.md
│   ├── CODE_INDEX.md
│   └── GITHUB_UPLOAD_STEPS.md
├── labs/
│   ├── lab01_setup/
│   ├── lab02_first_script/
│   ├── lab03_install_libraries/
│   ├── lab04_jupyter_intro/
│   ├── lab05_clean_roster/
│   ├── lab06_survey_summary/
│   ├── lab07_combine_csv_files/
│   ├── lab08_publication_chart/
│   ├── lab09_batch_rename/
│   ├── lab10_extract_text_from_pdfs/
│   ├── lab11_count_keywords/
│   ├── lab12_streamlit_dashboard/
│   ├── lab13_simple_gui_tool/
│   ├── lab14_image_processing/
│   ├── lab15_audio_transcript_organizer/
│   └── lab16_final_project_template/
└── utilities/
    ├── create_sample_files.py
    └── verify_environment.py
```

## Quick start

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create a virtual environment.
4. Install the required packages.
5. Run one lab at a time.

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python utilities\verify_environment.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python utilities/verify_environment.py
```

## Important safety rule

Do not run these scripts on original, sensitive, confidential, student, clinical, human-subjects, proprietary, or production data. Use small test files and copies first. Verify every output before using it in a report, manuscript, presentation, class material, or administrative workflow.

## Suggested GitHub repository description

> Beginner-friendly Python labs for the AIRCAC AI-Assisted Coding and Research Automation Handbook, using VS Code, GitHub Copilot, pandas, Matplotlib, Streamlit, Tkinter, pypdf, and Pillow.

## Suggested topics

`aircac`, `ai-assisted-coding`, `github-copilot`, `vscode`, `python`, `research-automation`, `non-coders`, `data-cleaning`, `streamlit`, `jupyter`, `education`
