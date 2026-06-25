"""Lab 3: Check whether common AIRCAC libraries are installed."""

PACKAGES = [
    ("pandas", "pandas"),
    ("matplotlib", "matplotlib"),
    ("openpyxl", "openpyxl"),
    ("pypdf", "pypdf"),
    ("PIL", "Pillow"),
    ("streamlit", "streamlit"),
]


def check(import_name: str, display_name: str) -> None:
    try:
        module = __import__(import_name)
        version = getattr(module, "__version__", "installed")
        print(f"OK: {display_name} version {version}")
    except ImportError:
        print(f"MISSING: {display_name}")


for import_name, display_name in PACKAGES:
    check(import_name, display_name)
