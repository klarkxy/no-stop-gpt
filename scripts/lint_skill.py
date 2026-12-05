#!/usr/bin/env python3
"""Validate skill structure, UTF-8/LF hygiene, license sync, and local links."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "no-stop-gpt"

REQUIRED_FILES = [
    ROOT / "README.md",
    ROOT / "README.zh-CN.md",
    ROOT / "LICENSE.txt",
    SKILL_DIR / "SKILL.md",
    SKILL_DIR / "agents" / "openai.yaml",
    SKILL_DIR / "LICENSE.txt",
]

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


def check_text_hygiene(path: Path, errors: list[str]) -> str:
    raw = path.read_bytes()
    if b"\r\n" in raw:
        errors.append(f"CRLF line endings found in {path.relative_to(ROOT)}")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"Invalid UTF-8 in {path.relative_to(ROOT)}: {exc}")
        return ""


def check_frontmatter(skill_md: Path, text: str, errors: list[str]) -> None:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"Missing YAML frontmatter in {skill_md.relative_to(ROOT)}")
        return
    fm = match.group(1)
    if not re.search(r"^name:\s*no-stop-gpt\s*$", fm, re.M):
        errors.append("SKILL.md frontmatter must declare `name: no-stop-gpt`")
    if not re.search(r"^description:\s*.+", fm, re.M):
        errors.append("SKILL.md frontmatter must declare a non-empty `description`")


def check_links(md_path: Path, text: str, errors: list[str]) -> None:
    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        file_part = target.split("#", 1)[0]
        if not file_part:
            continue
        resolved = (md_path.parent / file_part).resolve()
        if not resolved.exists():
            errors.append(f"Broken link in {md_path.relative_to(ROOT)}: {target}")


def main() -> int:
    errors: list[str] = []

    for req in REQUIRED_FILES:
        if not req.is_file():
            errors.append(f"Missing required file: {req.relative_to(ROOT)}")

    if (ROOT / "LICENSE.txt").is_file() and (SKILL_DIR / "LICENSE.txt").is_file():
        if (ROOT / "LICENSE.txt").read_bytes() != (SKILL_DIR / "LICENSE.txt").read_bytes():
            errors.append("skills/no-stop-gpt/LICENSE.txt differs from root LICENSE.txt")

    md_files = [ROOT / "README.md", ROOT / "README.zh-CN.md", SKILL_DIR / "SKILL.md"]
    md_files.extend(sorted((SKILL_DIR / "references").glob("*.md")))

    for md in md_files:
        if not md.is_file():
            continue
        text = check_text_hygiene(md, errors)
        if md == SKILL_DIR / "SKILL.md":
            check_frontmatter(md, text, errors)
        check_links(md, text, errors)

    yaml_path = SKILL_DIR / "agents" / "openai.yaml"
    if yaml_path.is_file():
        check_text_hygiene(yaml_path, errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(md_files)} Markdown files, YAML metadata, and LICENSE sync.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
