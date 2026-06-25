# Setup Guide

## 1. Install Python

Install Python 3.10 or newer from the official Python website. On Windows, check **Add python.exe to PATH** during installation.

## 2. Install Visual Studio Code

Install Visual Studio Code and add the Python, Jupyter, and GitHub Copilot extensions.

## 3. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Install packages

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 5. Verify the environment

```bash
python utilities/verify_environment.py
```

Expected result: each library reports `OK` or the script explains what is missing.
