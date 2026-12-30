# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json
import re
import sys
from pathlib import Path

LAYOUT = Path(__file__).resolve().parent.parent / "rules" / "directory-layout.md"
ROW = re.compile(r"^\| *`([^`/]+)/` *\|", re.MULTILINE)


def prepare(skill, names):
    created = []
    for name in names:
        folder = skill / name
        if not folder.is_dir():
            folder.mkdir()
            created.append(f"{name}/")
        if not any(folder.iterdir()):
            (folder / ".gitkeep").touch()

    unexpected = [p for p in skill.iterdir() if p.name not in {"SKILL.md", *names}]
    for name in names:
        unexpected.extend(p for p in (skill / name).iterdir() if p.is_dir())
    return {
        "created": created,
        "unexpected": sorted(p.relative_to(skill).as_posix() for p in unexpected),
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法：uv run --script scripts/prepare_directories.py <目標 Skill 資料夾完整路徑>")
    skill = Path(sys.argv[1])
    if not (skill / "SKILL.md").is_file():
        sys.exit(f"找不到 SKILL.md：{skill}")
    names = ROW.findall(LAYOUT.read_text(encoding="utf-8"))
    if not names:
        sys.exit(f"目錄表沒有列出任何目錄：{LAYOUT}")
    print(json.dumps(prepare(skill, names), indent=2))
