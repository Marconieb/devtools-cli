import subprocess
from pathlib import Path

def git_status(directory: Path):
    result = subprocess.run(["git", "status", "--short", "--branch"],
                            cwd=directory, text=True, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "git status failed")
    return result.stdout.rstrip()
