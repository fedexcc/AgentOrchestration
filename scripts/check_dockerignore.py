"""Enforce required docker context ignore rules."""

from pathlib import Path
import sys


REQUIRED_PATTERNS = {
    ".env",
    ".env.*",
    "*.local",
    "*.secret",
    "__pycache__/",
    "*.pyc",
    ".pytest_cache/",
    ".venv/",
    "*.log",
    ".git/",
}


def main() -> int:
    dockerignore = Path(".dockerignore")
    if not dockerignore.exists():
        print("Missing .dockerignore file")
        return 1

    entries = {
        line.strip()
        for line in dockerignore.read_text().splitlines()
        if line.strip() and not line.strip().startswith("#")
    }

    missing = sorted(REQUIRED_PATTERNS - entries)
    if missing:
        print("Missing required .dockerignore entries:")
        for item in missing:
            print(f"- {item}")
        return 1

    print(".dockerignore policy check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
