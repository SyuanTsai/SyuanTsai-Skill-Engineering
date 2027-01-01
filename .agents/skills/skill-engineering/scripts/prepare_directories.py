# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import argparse
import json
import re
import sys
from pathlib import Path

LAYOUT = Path(__file__).resolve().parent.parent / "rules" / "directory-layout.md"
ROW = re.compile(r"^\| *`([^`/]+)/` *\|", re.MULTILINE)


def prepare(skill, names, requested):
    created = []
    missing = []
    conflicts = []
    unexpected = [p for p in skill.iterdir() if p.name not in {"SKILL.md", *names}]
    for name in names:
        folder = skill / name
        if folder.is_dir():
            entries = list(folder.iterdir())
            if entries:
                unexpected.extend(p for p in entries if p.is_dir())
                continue
        elif folder.exists() or folder.is_symlink():
            conflicts.append(name)
            continue

        if name in requested:
            folder.mkdir(exist_ok=True)
            (folder / ".gitkeep").touch(exist_ok=False)
            created.append(f"{name}/")
        else:
            missing.append(f"{name}/")

    return {
        "created": sorted(created),
        "missing": sorted(missing),
        "conflicts": sorted(conflicts),
        "unexpected": sorted(p.relative_to(skill).as_posix() for p in unexpected),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("skill", type=Path)
    parser.add_argument("directories", nargs="*")
    args = parser.parse_args()
    skill = args.skill
    if not (skill / "SKILL.md").is_file():
        sys.exit(f"找不到 SKILL.md：{skill}")
    names = ROW.findall(LAYOUT.read_text(encoding="utf-8"))
    if not names:
        sys.exit(f"目錄表沒有列出任何目錄：{LAYOUT}")
    unknown = [d for d in args.directories if d.removesuffix("/") not in names]
    if unknown:
        sys.exit(f"目錄表沒有列出：{', '.join(unknown)}")
    requested = {d.removesuffix("/") for d in args.directories}
    print(json.dumps(prepare(skill, names, requested), indent=2))
