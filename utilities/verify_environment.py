"""Verify that the AIRCAC Python environment has the required packages."""

import sys

REQUIRED = [
    "pandas",
    "matplotlib",
    "openpyxl",
    "pypdf",
    "PIL",
    "streamlit",
]

DISPLAY_NAMES = {"PIL": "Pillow"}


def check_package(import_name: str) -> None:
    """Import one package and print a beginner-friendly status message."""
    label = DISPLAY_NAMES.get(import_name, import_name)
    try:
        module = __import__(import_name)
        version = getattr(module, "__version__", "installed")
        print(f"OK: {label} ({version})")
    except ImportError:
        print(f"MISSING: {label}. Install it with: python -m pip install -r requirements.txt")


print(f"Python version: {sys.version.split()[0]}")
for package in REQUIRED:
    check_package(package)
