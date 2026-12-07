#!/usr/bin/env python3
"""Create a new TIL Markdown note from template and update README.md."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import unicodedata
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent


def slugify(text: str) -> str:
    """Convert any English or Vietnamese text into a clean ASCII kebab-case slug."""
    text = text.replace("đ", "d").replace("Đ", "D")
    normalized = unicodedata.normalize("NFKD", text)
    ascii_only = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_only.lower()).strip("-")
    return slug or "untitled-note"


def build_note_content(title: str, category: str, tags: list[str], today: str) -> str:
    tag_list = tags if tags else [category]
    formatted_tags = ", ".join(f"`{t}`" for t in tag_list)
    return (
        f"# {title}\n\n"
        f"- **Date / Ngày:** {today}\n"
        f"- **Tags:** {formatted_tags}\n\n"
        "## Context / Vấn đề gặp phải\n\n"
        "<!-- Describe the context or problem briefly -->\n\n"
        "## Solution / Ghi chú chính\n\n"
        "```bash\n"
        "# Add command, code snippet, or configuration here\n"
        "```\n\n"
        "## References / Tài liệu tham khảo\n\n"
        "- [Reference Title](https://example.com)\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new TIL note and refresh README.md.",
        epilog='Example: python scripts/new_til.py docker "Multi-stage builds"',
    )
    parser.add_argument("category", help="Category folder name (e.g., git, kubernetes, python)")
    parser.add_argument("title", help="Short title of the TIL note (EN, VI, or bilingual)")
    parser.add_argument(
        "--tags",
        nargs="*",
        default=[],
        help="Optional list of tags (defaults to category name)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the file if it already exists",
    )
    parser.add_argument(
        "--no-update",
        action="store_true",
        help="Skip auto-updating README.md",
    )
    args = parser.parse_args()

    category_slug = slugify(args.category)
    file_slug = slugify(args.title)

    category_dir = ROOT / category_slug
    category_dir.mkdir(parents=True, exist_ok=True)

    note_path = category_dir / f"{file_slug}.md"
    if note_path.exists() and not args.force:
        print(f"Error: {note_path.relative_to(ROOT)} already exists. Use --force to overwrite.", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    content = build_note_content(args.title.strip(), category_slug, args.tags, today)
    note_path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Created: {note_path.relative_to(ROOT)}")

    if not args.no_update:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import update_readme

        update_readme.update_readme()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
