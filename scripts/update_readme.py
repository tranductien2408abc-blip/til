#!/usr/bin/env python3
"""Scan TIL category folders and auto-update README.md index and badge count."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import quote

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"

IGNORED_DIRS = {
    ".git",
    ".github",
    "scripts",
    "assets",
    "images",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
}

INDEX_START = "<!-- TIL:START -->"
INDEX_END = "<!-- TIL:END -->"
BADGE_START = "<!-- TIL:BADGE:START -->"
BADGE_END = "<!-- TIL:BADGE:END -->"

DATE_RE = re.compile(r"^\s*[-*]\s*\*\*Date[^*]*:\*\*\s*(\d{4}-\d{2}-\d{2})", re.IGNORECASE)


def extract_metadata(md_path: Path) -> tuple[str, str | None]:
    """Return (title, date) from a Markdown TIL file."""
    title: str | None = None
    date: str | None = None

    with md_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            stripped = line.strip()
            if title is None and stripped.startswith("# "):
                title = stripped[2:].strip()
                continue
            if date is None:
                match = DATE_RE.match(stripped)
                if match:
                    date = match.group(1)
            if title is not None and date is not None:
                break

    if not title:
        title = md_path.stem.replace("-", " ").replace("_", " ").title()

    return title, date


def format_category_name(folder_name: str) -> str:
    """Format folder name for display in README headings."""
    special_names = {
        "ai": "AI",
        "aws": "AWS",
        "ci-cd": "CI/CD",
        "cli": "CLI",
        "css": "CSS",
        "devops": "DevOps",
        "dsa": "DSA",
        "gcp": "GCP",
        "git": "Git",
        "go": "Go",
        "graphql": "GraphQL",
        "html": "HTML",
        "http": "HTTP",
        "javascript": "JavaScript",
        "k8s": "Kubernetes",
        "kubernetes": "Kubernetes",
        "linux": "Linux",
        "macos": "macOS",
        "nodejs": "Node.js",
        "postgresql": "PostgreSQL",
        "powershell": "PowerShell",
        "python": "Python",
        "sql": "SQL",
        "typescript": "TypeScript",
        "vscode": "VS Code",
    }
    lower = folder_name.lower()
    if lower in special_names:
        return special_names[lower]
    return folder_name.replace("-", " ").replace("_", " ").title()


def make_anchor(heading: str) -> str:
    """Generate a GitHub-compatible Markdown heading anchor."""
    anchor = heading.lower().strip()
    anchor = re.sub(r"[^\w\s-]", "", anchor)
    anchor = re.sub(r"\s+", "-", anchor)
    return anchor


def collect_tils() -> dict[str, list[tuple[str, str, str | None]]]:
    """Collect TIL notes grouped by category folder."""
    categories: dict[str, list[tuple[str, str, str | None]]] = {}

    for entry in sorted(ROOT.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir():
            continue
        if entry.name in IGNORED_DIRS or entry.name.startswith((".", "_")):
            continue

        notes: list[tuple[str, str, str | None]] = []
        for md_file in sorted(entry.glob("*.md"), key=lambda p: p.name.lower()):
            if md_file.name.lower() == "readme.md":
                continue
            title, date = extract_metadata(md_file)
            rel_path = f"{quote(entry.name)}/{quote(md_file.name)}"
            notes.append((title, rel_path, date))

        if notes:
            categories[entry.name] = notes

    return categories


def build_index_markdown(categories: dict[str, list[tuple[str, str, str | None]]]) -> tuple[str, int]:
    """Build the auto-generated Markdown section and return (content, total_count)."""
    total_notes = sum(len(items) for items in categories.values())
    total_cats = len(categories)

    if total_notes == 0:
        return "_No TIL notes yet. Run `python scripts/new_til.py <category> \"<title>\"` to add your first note!_", 0

    lines: list[str] = [
        f"_Total: **{total_notes}** notes across **{total_cats}** categories "
        f"/ Tổng cộng: **{total_notes}** ghi chú trong **{total_cats}** chủ đề._",
        "",
    ]

    # Quick category jump links
    jump_links = []
    for folder, items in categories.items():
        display = format_category_name(folder)
        anchor = make_anchor(display)
        jump_links.append(f"[{display} (#{len(items)})](#{anchor})")
    lines.append("**Jump to / Danh mục:** " + " · ".join(jump_links))
    lines.append("")

    # Category listings
    for folder, items in categories.items():
        display = format_category_name(folder)
        lines.append(f"### {display}")
        lines.append("")
        for title, rel_path, date in items:
            date_suffix = f" — `{date}`" if date else ""
            lines.append(f"- [{title}](./{rel_path}){date_suffix}")
        lines.append("")

    return "\n".join(lines).rstrip(), total_notes


def replace_between(text: str, start_marker: str, end_marker: str, replacement: str) -> str:
    """Replace content between two HTML comment markers."""
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        re.DOTALL,
    )
    if not pattern.search(text):
        raise ValueError(f"Markers not found in {README_PATH}: {start_marker} ... {end_marker}")
    return pattern.sub(f"{start_marker}\n{replacement}\n{end_marker}", text, count=1)


def update_readme(check_only: bool = False) -> bool:
    """Update README.md in place. Returns True if file changed (or would change)."""
    if not README_PATH.exists():
        raise FileNotFoundError(f"README not found at {README_PATH}")

    categories = collect_tils()
    index_md, total_notes = build_index_markdown(categories)
    badge_md = f"![TIL Count](https://img.shields.io/badge/TILs-{total_notes}-brightgreen?style=flat-square)"

    original = README_PATH.read_text(encoding="utf-8")
    updated = replace_between(original, BADGE_START, BADGE_END, badge_md)
    updated = replace_between(updated, INDEX_START, INDEX_END, index_md)

    changed = updated != original
    if changed and not check_only:
        README_PATH.write_text(updated, encoding="utf-8", newline="\n")

    print(f"Found {total_notes} TIL note(s) across {len(categories)} category(ies).")
    if check_only:
        print("README.md is out of date." if changed else "README.md is up to date.")
    else:
        print("Updated README.md." if changed else "README.md already up to date.")
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Auto-update README.md TIL index.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether README.md is up to date without writing changes.",
    )
    args = parser.parse_args()

    changed = update_readme(check_only=args.check)
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
