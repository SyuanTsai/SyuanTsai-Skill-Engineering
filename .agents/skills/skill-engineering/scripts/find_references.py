# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json
import os
import re
import stat
import sys
from pathlib import Path
from urllib.parse import unquote

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
FENCE = re.compile(r"^\s*(`{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
LINK = re.compile(
    r"(?:\[[^\]]*\]\(|^\s*\[[^\]]+\]:)\s*"  # 行內連結或參照定義
    r"(<[^>]+>|(?:[^\s()]|\([^()]*\))+)"  # 只取路徑，略過標題
)


def missing_links(path, lines):
    fence = 0
    for number, line in enumerate(lines, 1):
        marker = FENCE.match(line)
        if fence:
            if marker and len(marker[1]) >= fence and not marker[2].strip():
                fence = 0
            continue
        if marker and "`" not in marker[2]:
            fence = len(marker[1])
            continue

        for link in LINK.findall(INLINE_CODE.sub("", line)):
            link = link.strip("<>")
            name = link.partition("#")[0]
            if not name or re.match(r"[a-zA-Z][\w+.-]*:|[/\\]", name):
                continue
            if not (path.parent / unquote(name)).exists():
                yield number, link


def skip_subdir(path):
    if path.name in SKIP_DIRS:
        return True
    if os.name != "nt":
        return False
    # os.walk 預設略過符號連結，但仍可能進入 Windows junction。
    try:
        return path.lstat().st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT
    except OSError:
        return True


def scan(root, target):
    _, folders, files = next(os.walk(root), (None, [], []))
    paths = [Path(name) for name in files]
    skills = set()
    for skill in folders:
        if skill in SKIP_DIRS:
            continue
        for folder, dirs, files in os.walk(root / skill):
            folder = Path(folder)
            dirs[:] = [d for d in dirs if not skip_subdir(folder / d)]
            relative = folder.relative_to(root)
            if len(relative.parts) == 1 and "SKILL.md" in files:
                skills.add(skill)
            paths.extend(relative / name for name in files)

    names = "|".join(map(re.escape, sorted(skills | {target})))
    mention = re.compile(rf"(?<![A-Za-z0-9_-])(?:{names})(?![A-Za-z0-9_-])")
    result = {
        "target": target,
        "exists": target in skills,
        "references_to_target": [],
        "references_from_target": [],
        "broken_links": [],
        "unresolved_template_links": [],
        "unscanned_files": [],
    }

    for relative in sorted(paths):
        path = root / relative
        file = relative.as_posix()
        owner = relative.parts[0] if len(relative.parts) > 1 else None
        try:
            data = path.read_bytes()
            if data.startswith((b"\xff\xfe", b"\xfe\xff")):
                lines = data.decode("utf-16").splitlines()
            elif b"\x00" in data:
                continue
            else:
                lines = data.decode("utf-8-sig").splitlines()
        except (OSError, UnicodeDecodeError):
            result["unscanned_files"].append(file)
            continue

        for number, line in enumerate(lines, 1):
            for skill in dict.fromkeys(mention.findall(line)):
                if owner == target and skill != target:
                    result["references_from_target"].append(
                        {"skill": skill, "file": file, "line": number}
                    )
                elif owner != target and skill == target:
                    result["references_to_target"].append({"file": file, "line": number})

        if path.suffix.lower() == ".md":
            in_template = "templates" in relative.parts[:-1]
            key = "unresolved_template_links" if in_template else "broken_links"
            for number, link in missing_links(path, lines):
                result[key].append({"file": file, "line": number, "link": link})
    return result


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("用法：uv run --script scripts/find_references.py <skills 資料夾完整路徑> <目標 Skill 名稱>")
    root = Path(sys.argv[1])
    if not root.is_dir():
        sys.exit(f"找不到 skills 資料夾：{root}")
    print(json.dumps(scan(root, sys.argv[2]), indent=2))
