"""Sets everything up. On Windows you can double-click setup.bat instead.

    python install.py

It makes a private .venv folder, installs requirements.txt, and creates your
.env file. It is safe to run again. The result is saved in setup_log.txt.
"""
import os
import shutil
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def main():
    with open(ROOT / "setup_log.txt", "w", encoding="utf-8") as log:
        def say(text):
            print(text, flush=True)
            log.write(text + "\n")
            log.flush()

        say("Python " + sys.version.split()[0])
        if sys.version_info < (3, 12):
            say("FAILED: please install Python 3.12 or newer from python.org")
            return 1
        if not PYTHON.exists():
            say("Making the .venv folder ...")
            venv.create(VENV, with_pip=True)
        if not (ROOT / ".env").exists():
            shutil.copy(ROOT / ".env.example", ROOT / ".env")
            say("Created .env for your key")
        say("Installing packages. This takes a few minutes ...")
        run = subprocess.Popen(
            [str(PYTHON), "-m", "pip", "install", "--no-input",
             "--disable-pip-version-check", "-r", "requirements.txt"],
            cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8", errors="replace")
        for line in run.stdout:
            say(line.rstrip())
        if run.wait():
            say("FAILED: read the last lines above")
            return 1
        say("DONE. Next: open .env, paste your key, and save.")
        return 0


if __name__ == "__main__":
    sys.exit(main())
