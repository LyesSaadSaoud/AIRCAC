"""Lab 1: Confirm that Python can run a simple AIRCAC setup check."""

import platform
import sys

print("AIRCAC setup check")
print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version.split()[0]}")
print(f"Operating system: {platform.system()} {platform.release()}")
print("Setup check complete.")
