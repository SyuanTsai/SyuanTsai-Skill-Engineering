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
REFERENCE = re.compile(r"(?<![A-Za-z0-9_-])(?:[0-9]+-[0-9]+|Phase +[0-9]+)(?![A-Za-z0-9_-])")
ACTION = re.compile(rf"(?:回到|跳到)\s*({REFERENCE.pattern})|到此結束|直接結束|結束流程|流程結束|結束")
URL = r"\((?:[^()]|\([^()]*\))*\)"
ESCAPES = str.maketrans({c: f"#{ord(c)};" for c in '"<>#&'})
NOTICE = "由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。"


def parse(lines):
    if "# SOP" not in lines:
        sys.exit(f"第 {len(lines) + 1} 行（檔尾）：找不到 # SOP\n未更新流程圖。")
    start = lines.index("# SOP") + 1
    phases, steps, errors = {}, [], []
    count = 0
    for number, line in enumerate(lines[start:], start + 1):
        if not line.strip():
            continue
        if phase := PHASE.fullmatch(line):
            if phases and not count:
                errors.append(f"第 {header} 行：Phase {len(phases)} 沒有步驟")
            if phase[1] != str(len(phases) + 1):
                errors.append(f"第 {number} 行「{line}」：Phase 編號不連續，應為 Phase {len(phases) + 1}")
            phases[f"Phase {phase[1]}"] = phase[2]
            header, count = number, 0
            continue
        step = STEP.fullmatch(line)
        if not step:
            errors.append(f"第 {number} 行「{line}」：Phase 標題或步驟格式錯誤")
            continue
        count += 1
        if not phases:
            errors.append(f"第 {number} 行「{line}」：應先有 ## Phase 1 -- 名稱")
        elif step[1] != f"{len(phases)}-{count}":
            errors.append(f"第 {number} 行「{line}」：步驟編號不連續，應為 {len(phases)}-{count}")
        steps.append((number, *step.groups()))
    if not phases and not steps:
        errors.append(f"第 {start} 行：# SOP 沒有步驟")
    elif phases and not count:
        errors.append(f"第 {header} 行：Phase {len(phases)} 沒有步驟")
    return phases, steps, errors


def label(text):
    text = re.sub(r"在本 Skill 的資料夾用 `uv run --script scripts/([^` /]+\.py)[^`]*`\s*", r"用 \1 ", text)
    text = re.sub(r"\[([^]]*)\]" + URL, r"\1", text)
    return text.replace("`", "").translate(ESCAPES)


def clauses(body):
    # 等長遮蔽，讓標籤與錯誤訊息可依位置取回原文。
    masked = re.sub(r"(`+).*?\1|(?<=\])" + URL, lambda m: "·" * len(m[0]), body)
    start, separator = 0, ""
    for boundary in re.finditer(r"[。；，]?\s*否則|[。；]|$", masked):
        yield separator, body[start:boundary.start()], masked[start:boundary.start()]
        separator = boundary[0].removesuffix("否則")
        start = boundary.start() + len(separator)


def check_actions(clause, ids):
    actions = list(ACTION.finditer(clause))
    problems = []
    if len(actions) > 1:
        problems.append("同一子句有多個跳轉或結束")
    targets = set()
    destination = "finish"
    for action in actions:
        before = clause[:action.start()]
        if action[1]:
            targets.add(action.start(1))
            target = " ".join(action[1].split())
            destination = ids.get(target)
            if not destination:
                problems.append(f"跳轉目標 {target} 不存在")
            if before.endswith(("不", "不要", "不可", "不得", "勿")):
                problems.append("跳轉詞前有否定詞")
        elif action.end() != len(clause) or (
            action[0] == "結束" and before.strip() and not before.endswith(("，", "後", "就", "則"))
        ):
            problems.append("無法辨識結束寫法")
    for ref in REFERENCE.finditer(clause):
        if ref.start() in targets or clause[:ref.start()].rstrip().endswith(("不進入", "不執行")):
            continue
        if not clause[ref.end():].lstrip().startswith("的"):
            problems.append(f"{ref[0]} 未畫成線")
    return actions[0] if actions else None, destination, problems


def branches(body, ids, errors, location):
    summary, edges, conditions = "", [], []
    first = advance = True
    for separator, raw, clause in clauses(body):
        if separator.startswith("。"):
            first = False
            conditions.clear()
        clause = clause.rstrip()
        condition = re.search("若|如果|否則", clause)
        action, destination, problems = check_actions(clause, ids)
        if action and not problems:
            if condition and condition.end() <= action.start():
                end = action.start()
                if action[0] == "結束" and clause[:end].endswith("後"):
                    end -= 1
                title = condition[0] + raw[condition.end():end].rstrip(" ，則就")
                edges.append(f'-.->|"{label(title)}"| {destination}')
                if condition[0] == "否則" and conditions and all(conditions):
                    advance = False
            elif not conditions and clause.strip() == action[0]:
                edges.append(f"--> {destination}")
                advance = False
            else:
                problems.append("跳轉或結束缺少明確條件，或不是獨立的無條件指令")
        if problems:
            errors.append(f"{location}「{raw.strip()}」：{'、'.join(problems)}。建議寫法：「若…，回到 1-2」或「若…，到此結束」")
        if condition:
            conditions.append(bool(action))
        if first and not action and raw.strip():
            summary += (separator if summary else "") + raw
    # 整句都畫成線時，格子仍顯示原句，避免空白。
    return label(summary.strip() or body.partition("。")[0]), edges, advance


def draw(phases, steps, errors):
    ids = {name: f"p{i}" for i, name in enumerate(phases, 1)}
    ids.update({key: f"s{key}" for _, key, _, _ in steps})
    mapped = {}
    for number, key, verb, body in steps:
        mapped[key] = verb, *branches(body, ids, errors, f"第 {number} 行，步驟 {key}")
    if errors:
        sys.exit("\n".join(errors + ["未更新流程圖。"]))

    nodes = ["flowchart TD", '    start("開始")']
    edges = ["    start --> s1-1"]
    for key, successor in pairwise([*mapped, None]):
        verb, text, outgoing, advance = mapped[key]
        if key.endswith("-1"):
            if key != "1-1":
                nodes.append("    end")
            phase = "Phase " + key.split("-")[0]
            nodes.append(f'    subgraph {ids[phase]}["{phase}：{label(phases[phase])}"]')
        edges.extend(f"    {ids[key]} {edge}" for edge in outgoing)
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
    return "\n".join(nodes + edges + styles)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法：uv run --script scripts/draw_flowchart.py <目標 Skill 資料夾完整路徑>")
    skill = Path(sys.argv[1]).resolve()
    source = skill / "SKILL.md"
    if not source.is_file():
        sys.exit(f"找不到 SKILL.md：{skill}\n未更新流程圖。")
    chart = draw(*parse(source.read_text(encoding="utf-8-sig").splitlines()))
    output = skill / "references" / "flowchart.md"
    output.parent.mkdir(exist_ok=True)
    content = f"# {skill.name} 流程圖\n\n{NOTICE}\n\n```mermaid\n{chart}\n```\n"
    output.write_text(content, encoding="utf-8", newline="\n")
    (output.parent / ".gitkeep").unlink(missing_ok=True)
    print(json.dumps({"file": str(output)}))
