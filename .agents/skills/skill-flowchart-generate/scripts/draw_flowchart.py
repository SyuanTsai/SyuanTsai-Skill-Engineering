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
URL = r"\((?:[^()]|\([^()]*\))*\)"
MASK = re.compile(r"(`+)(.*?)\1|「[^」]*」|(?<=\])" + URL)
TARGET = r"[0-9]+-[0-9]+|Phase +[0-9]+"
WHEN = r"若\s*[^，\s][^，]*"
BRANCH = re.compile(
    rf"(?:(?P<when>{WHEN})，|(?P<otherwise>否則)，?)?"
    rf"(?:(?:回到|跳到) +(?P<target>{TARGET})(?: +對應的步驟)?|到此結束)"
    rf"|(?P<after>{WHEN}，(?P<action>\s*[^，\s].*))後結束"
)
FLOW = re.compile(
    r"回到|跳到|跳至|[回到過至做行入][上前下]一步|從頭|重新開始|重來|否則(?:若|如果)"
    r"|(?:結束|停止|終止|中止)(?!日期|時間|時刻|時|點|碼|狀態|條件|標記|符號|前|後(?!續))"
    r"|跳過|略過|不再?繼續|(?:後續|其餘|剩餘|剩下的?|接下來的?)(?:步驟|流程)"
)
REFERENCE = re.compile(
    rf"(?<![A-Za-z0-9_-])(?:{TARGET})(?![A-Za-z0-9_-])"
    r"(?!\s*(?:的|[頁個次天人項名條行章節筆週月年元%]|小時|分鐘))"
)
GUIDE = """建議寫法（T 如 1-2 或 Phase 4，可接「 對應的步驟」）：
1. 若{條件}，回到 T／若{條件}，跳到 T
2. 若{條件}，到此結束／若{條件}，{動作}後結束
3. 否則回到 T／否則跳到 T／否則到此結束（緊接「若」子句，否則後可加「，」）
4. 回到 T／跳到 T／到此結束（步驟最後一個子句，同句前面不得有條件分支）
一般文字可用「」或反引號包起來。"""
ESCAPES = str.maketrans({c: f"#{ord(c)};" for c in '"<>#&'})
MARKER = "由 `skill-flowchart-generate` 依 `SKILL.md` 產生"
NOTICE = MARKER + "，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。"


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


def flow_errors(text, ids):
    if word := FLOW.search(text):
        yield f"流程用語「{word[0]}」不符合跳轉或結束寫法"
    for ref in REFERENCE.finditer(text):
        prefix = text[:ref.start()].rstrip()
        if " ".join(ref[0].split()) in ids and not prefix.endswith(("第", "不進入", "不執行")):
            yield f"參照 {ref[0]} 未依規定寫成跳轉"


def branches(body, ids, errors, location):
    # 遮蔽後仍可用相同位置取回原文，包含引號內的句號與分號。
    masked = MASK.sub(lambda m: m[0] if m[2] and re.fullmatch(TARGET, m[2]) else "·" * len(m[0]), body)
    parts = [m for m in re.finditer(r"[^；。]+", masked) if m[0].strip()]
    summary, edges, conditions = [], [], []
    advance, conditional = True, False
    previous, first_end = 0, len(masked.partition("。")[0])
    for part in parts:
        if "。" in masked[previous:part.start()]:
            conditional = False
        previous = part.end()
        raw = body[part.start():part.end()].strip()
        clause = part[0].strip()
        match = BRANCH.fullmatch(clause)
        title = (match["when"] or match["after"] or match["otherwise"] or "") if match else clause
        problems = list(flow_errors(title, ids))
        if match:
            if match["action"] and match["action"].lstrip().startswith(("不", "勿", "別", "禁止", "避免")):
                problems.append("結束前的動作不可用否定詞開頭")
            destination = "finish"
            if match["target"]:
                target = " ".join(match["target"].split())
                if not (destination := ids.get(target)):
                    problems.append(f"跳轉目標 {target} 不存在")
            if match["otherwise"]:
                if not conditions:
                    problems.append("否則必須緊接在以「若」開頭的子句後")
                elif all(conditions):
                    advance = False
            if title:
                edges.append(f'-.->|"{label(raw[:len(title)])}"| {destination}')
            else:
                if part != parts[-1] or conditional:
                    problems.append("無條件跳轉或結束必須在步驟最後，且同句前面不能有「若」開頭或含「否則」的子句")
                edges.append(f"--> {destination}")
                advance = False
        elif part.start() < first_end:
            summary.append(raw)
        if problems:
            errors.append(f"{location}「{raw}」：{'、'.join(problems)}")
        # 連續的「若」可跨句，只有無條件指令的限制在句號處重設。
        if clause.startswith("若"):
            conditions.append(bool(match))
        else:
            conditions.clear()
        conditional |= clause.startswith("若") or "否則" in clause
    return label("；".join(summary) or body[:first_end]), edges, advance


def draw(phases, steps, errors):
    ids = {name: f"p{i}" for i, name in enumerate(phases, 1)}
    ids.update({key: f"s{key}" for _, key, _, _ in steps})
    mapped = {}
    for number, key, verb, body in steps:
        mapped[key] = verb, *branches(body, ids, errors, f"第 {number} 行，步驟 {key}")
    if errors:
        sys.exit("\n".join(errors + [GUIDE, "未更新流程圖。"]))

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
    output = skill / "references" / "flowchart.md"
    if output.is_file() and MARKER.encode() not in output.read_bytes():
        sys.exit(f"{output} 是人工檔案，請先改名或移走。\n未更新流程圖。")
    chart = draw(*parse(source.read_text(encoding="utf-8-sig").splitlines()))
    output.parent.mkdir(exist_ok=True)
    content = f"# {skill.name} 流程圖\n\n{NOTICE}\n\n```mermaid\n{chart}\n```\n"
    output.write_text(content, encoding="utf-8", newline="\n")
    (output.parent / ".gitkeep").unlink(missing_ok=True)
    print(json.dumps({"file": str(output)}))
