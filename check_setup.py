"""Run this first:  python check_setup.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "apps"))

print("Python", sys.version.split()[0],
      "OK" if sys.version_info >= (3, 12) else "-> please install 3.12 or newer")
try:
    import brain
except ImportError as error:
    sys.exit(f"A package is missing: {error}\n"
             "Run: pip install -r requirements.txt")
try:
    print("Provider:", brain.provider(), "| Model:", brain.model())
    print("Test answer:", brain.ask("Reply with the single word: ready"))
except Exception as error:
    sys.exit(f"Not ready yet.\n{error}")
print("All set.")
