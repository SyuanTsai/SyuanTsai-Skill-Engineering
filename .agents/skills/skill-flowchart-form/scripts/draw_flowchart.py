# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json
import re
import sys
from itertools import pairwise
from pathlib import Path

PHASE = re.compile(r"## Phase ([0-9]+) -- (\S.*)")
STEP = re.compile(r"- ([0-9]+-[0-9]+)\. `(READ|THINK|WRITE|DELEGATE)` (\S.*)")
REFERENCE = r"[0-9]+-[0-9]+|Phase +[0-9]+"
JUMP = re.compile(rf"(?:回到|跳到)\s*({REFERENCE})|(?:到此結束|後結束)$")
ESCAPES = str.maketrans({c: f"#{ord(c)};" for c in '"<>#&'})
NOTICE = "由 `skill-flowchart-form` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。"


def parse(lines):
    if "# SOP" not in lines:
        sys.exit(f"第 {len(lines) + 1} 行（檔尾）：找不到 # SOP")
    start = lines.index("# SOP") + 1
    phases, steps = {}, {}
    count = 0
    for number, line in enumerate(lines[start:], start + 1):
        if not line.strip():
            continue
        if phase := PHASE.fullmatch(line):
            if phases and not count:
                sys.exit(f"第 {header} 行：Phase {len(phases)} 沒有步驟")
            if phase[1] != str(len(phases) + 1):
                sys.exit(f"第 {number} 行：Phase 編號不連續，應為 Phase {len(phases) + 1}")
            phases[f"Phase {phase[1]}"] = phase[2]
            header, count = number, 0
            continue
        step = STEP.fullmatch(line)
        if not phases:
            sys.exit(f"第 {number} 行：應先有 ## Phase 1 -- 名稱")
        if not step:
            sys.exit(f"第 {number} 行：Phase 標題或步驟格式錯誤：{line}")
        count += 1
        if step[1] != f"{len(phases)}-{count}":
            sys.exit(f"第 {number} 行：步驟編號不連續，應為 {len(phases)}-{count}")
        steps[step[1]] = (number, step[2], step[3])
    if not phases:
        sys.exit(f"第 {start} 行：# SOP 沒有步驟")
    if not count:
        sys.exit(f"第 {header} 行：Phase {len(phases)} 沒有步驟")
    return phases, steps


def label(text):
    text = re.sub(r"在本 Skill 的資料夾用 `uv run --script scripts/([^` /]+\.py)[^`]*`\s*", r"用 \1 ", text)
    text = re.sub(r"\[([^]]*)\]\((?:[^()]|\([^()]*\))*\)", r"\1", text)
    return text.replace("`", "").translate(ESCAPES)


def draw(phases, steps):
    ids = {name: f"p{i}" for i, name in enumerate(phases, 1)}
    ids.update({key: f"s{key}" for key in steps})
    nodes = ["flowchart TD", '    start("開始")']
    edges, unmapped = ["    start --> s1-1"], []
    for key, successor in pairwise([*steps, None]):
        number, verb, body = steps[key]
        if key.endswith("-1"):
            if key != "1-1":
                nodes.append("    end")
            phase = "Phase " + key.split("-")[0]
            nodes.append(f'    subgraph {ids[phase]}["{phase}：{label(phases[phase])}"]')
        first = body.partition("。")[0]
        summary, advance = [], True
        for part in re.finditer("[^。；]+", body):
            clause = part[0]
            jumps = list(JUMP.finditer(clause.rstrip()))
            if not jumps:
                if re.search(REFERENCE, clause):
                    unmapped.append({"step": key, "clause": clause})
                if part.start() < len(first) and clause.strip():
                    summary.append(clause.strip())
            for jump in jumps:
                target = " ".join(jump[1].split()) if jump[1] else None
                if target and target not in ids:
                    sys.exit(f"第 {number} 行：步驟 {key} 的跳轉目標 {target} 不存在")
                before = clause[:jump.start()].rstrip().removesuffix("，")
                condition = before.rfind("若")
                if condition < 0:
                    advance = False
                    arrow = "-->"
                else:
                    arrow = f'-.->|"{label(before[condition:])}"|'
                edges.append(f"    {ids[key]} {arrow} {ids.get(target, 'finish')}")
        text = label("；".join(summary) or first)
        nodes.append(f'        {ids[key]}["{key} {verb}<br/>{text}"]:::{verb}')
        if advance:
            edges.append(f"    {ids[key]} --> {ids.get(successor, 'finish')}")
    nodes.extend(["    end", '    finish("結束")'])
    styles = [
        "    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554",
        "    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03",
        "    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22",
        "    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764",
    ]
    return "\n".join(nodes + edges + styles), unmapped


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法：uv run --script scripts/draw_flowchart.py <目標 Skill 資料夾完整路徑>")
    skill = Path(sys.argv[1]).resolve()
    source = skill / "SKILL.md"
    if not source.is_file():
        sys.exit(f"找不到 SKILL.md：{skill}")
    chart, unmapped = draw(*parse(source.read_text(encoding="utf-8-sig").splitlines()))
    output = skill / "references" / "flowchart.md"
    output.parent.mkdir(exist_ok=True)
    content = f"# {skill.name} 流程圖\n\n{NOTICE}\n\n```mermaid\n{chart}\n```\n"
    output.write_text(content, encoding="utf-8", newline="\n")
    (output.parent / ".gitkeep").unlink(missing_ok=True)
    print(json.dumps({"file": str(output), "unmapped": unmapped}))
