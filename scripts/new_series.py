#!/usr/bin/env python3
"""Usage: python scripts/new_series.py "Series Title" """
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    title = sys.argv[1].strip()
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if not slug:
        sys.exit("The title needs at least one letter or number.")
    folder = ROOT / "series" / slug
    if folder.exists():
        sys.exit(f"{folder} already exists.")
    (folder / "episodes").mkdir(parents=True)
    template = (ROOT / "templates" / "series-bible.md").read_text(encoding="utf-8")
    (folder / "bible.md").write_text(template.replace("[TITLE]", title.upper()), encoding="utf-8")
    print(f"Created {folder}")


if __name__ == "__main__":
    main()
