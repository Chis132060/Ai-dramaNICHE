#!/usr/bin/env python3
"""Print the repository canon needed to write a Pinoy serye episode."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERIES_ROOT = ROOT / "series"
EPISODE_RE = re.compile(r"^ep(\d+)-(script|shots)\.md$")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def safe_slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug or slug != value:
        raise ValueError(f"Use a lowercase series slug such as 'kasunduan', not {value!r}.")
    return slug


def episode_path(series_dir: Path, number: int, kind: str) -> Path:
    return series_dir / "episodes" / f"ep{number:02d}-{kind}.md"


def existing_episode_numbers(series_dir: Path) -> list[int]:
    numbers = set()
    for path in (series_dir / "episodes").glob("ep*-script.md"):
        match = EPISODE_RE.match(path.name)
        if match:
            numbers.add(int(match.group(1)))
    return sorted(numbers)


def append_file(parts: list[str], label: str, path: Path) -> None:
    if path.exists():
        parts.append(f"\n## {label}\n\nSource: `{path.relative_to(ROOT).as_posix()}`\n\n{read(path)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--series", help="lowercase series slug, for example kasunduan")
    parser.add_argument("--episode", type=int, help="episode to write; includes the previous episode")
    args = parser.parse_args()

    parts = ["# Ai-dramaNICHE repository context", "\nThis bundle is generated from the current repository. Treat it as canon."]

    if not args.series:
        folders = sorted(p.name for p in SERIES_ROOT.iterdir() if p.is_dir()) if SERIES_ROOT.exists() else []
        parts.append("\n## Available series\n\n" + ("\n".join(f"- `{name}`" for name in folders) or "- No series folders found."))
        print("\n".join(parts))
        return 0

    try:
        slug = safe_slug(args.series)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    series_dir = (SERIES_ROOT / slug).resolve()
    if not series_dir.is_relative_to(SERIES_ROOT.resolve()) or not series_dir.is_dir():
        print(f"error: series/{slug}/ does not exist", file=sys.stderr)
        return 1

    append_file(parts, "Series bible", series_dir / "bible.md")
    numbers = existing_episode_numbers(series_dir)
    if args.episode is not None:
        if args.episode < 1:
            print("error: --episode must be 1 or greater", file=sys.stderr)
            return 2
        previous = args.episode - 1
        if previous in numbers:
            append_file(parts, f"Previous episode {previous:02d} script", episode_path(series_dir, previous, "script"))
            append_file(parts, f"Previous episode {previous:02d} shots", episode_path(series_dir, previous, "shots"))
        else:
            parts.append(f"\n## Previous episode\n\nNo episode {previous:02d} files were found.")
    elif numbers:
        latest = numbers[-1]
        append_file(parts, f"Latest episode {latest:02d} script", episode_path(series_dir, latest, "script"))
        append_file(parts, f"Latest episode {latest:02d} shots", episode_path(series_dir, latest, "shots"))

    for name in ("00-content-rules.md", "01-writing-style.md", "02-story-engine.md", "03-characters.md"):
        append_file(parts, f"Guidance: {name}", ROOT / "knowledge" / name)

    print("\n".join(parts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
