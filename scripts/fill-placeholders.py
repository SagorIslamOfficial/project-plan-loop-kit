#!/usr/bin/env python3
"""Replace kit placeholders after you copy the folder into a repo."""

from __future__ import annotations

import argparse
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
TEXT_SUFFIXES = {
    ".md",
    ".yml",
    ".yaml",
    ".txt",
    ".example",
    ".py",
}
SPECIAL_NAMES = {"CODEOWNERS", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", "LICENSE"}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name == "fill-placeholders.py":
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in SPECIAL_NAMES:
            yield path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-name", required=True)
    parser.add_argument("--repo-slug", required=True, help="owner/repo")
    parser.add_argument("--main-branch", default="main")
    parser.add_argument("--local-url", required=True)
    parser.add_argument("--owner-github", required=True, help="GitHub username, no @")
    parser.add_argument("--owner-contact", required=True, help="private security contact")
    parser.add_argument("--root", default=".", help="repo root")
    args = parser.parse_args()

    replacements = {
        "PROJECT_NAME": args.project_name,
        "REPO_SLUG": args.repo_slug,
        "MAIN_BRANCH": args.main_branch,
        "LOCAL_URL": args.local_url,
        "OWNER_GITHUB": args.owner_github.lstrip("@"),
        "OWNER_CONTACT": args.owner_contact,
    }

    root = Path(args.root).resolve()
    changed = 0
    for path in iter_files(root):
        text = path.read_text(encoding="utf-8")
        new = text
        for old, value in replacements.items():
            new = new.replace(old, value)
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            changed += 1
            print(path.relative_to(root))

    print(f"Updated {changed} files. Fill CHECK_COMMANDS and setup blanks in docs/PROJECT.md by hand.")


if __name__ == "__main__":
    main()
