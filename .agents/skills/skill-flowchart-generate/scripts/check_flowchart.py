# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

MARK = "由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。"
ID, TEXT = r"([A-Za-z][A-Za-z0-9_]*)", r'"(?!(?:\s|<br/>)*")((?:[^"`<]|<br/>)+)"'
RESERVED = "end subgraph graph flowchart direction classdef class style linkstyle click call callback interpolate href default link tooltip acctitle accdescr td tb bt rl lr".split()
SHAPES = {
    "step": rf"{ID}\[{TEXT}\]:::step", "decision": rf"{ID}\{{{TEXT}\}}:::decision",
    "call": rf"{ID}\[\[{TEXT}\]\]:::tool", "group": rf"subgraph\s+{ID}\[{TEXT}\]",
    "start": r'(start)\(\["開始"\]\)', "finish": r'(finish)\(\["結束"\]\)',
}
STYLES = {"classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554",
          "classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03",
          "classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764"}

if len(sys.argv) != 2:
    sys.exit("用法：uv run --script scripts/check_flowchart.py <流程圖檔案的完整路徑>")
path = Path(sys.argv[1])
try:
    lines = [""] + [s.strip() for s in path.read_text(encoding="utf-8-sig").splitlines()]
except UnicodeDecodeError as exc:
    sys.exit(f"第 {exc.object[:exc.start].count(bytes([10])) + 1} 行：不是 UTF-8")
except OSError as exc:
    sys.exit(f"第 1 行：無法讀取 {path}（{exc}）")

errors, nodes, stack, members, edges = [], {}, [], defaultdict(list), []
def check(ok, n, message):
    if not ok:
        errors.append((n, message))
    return ok

fences = [i for i, s in enumerate(lines) if s.startswith("```")]
check([lines[i] for i in fences] == ["```mermaid", "```"], (fences[2:] or fences or [1])[0], "須有且只有一個完整的 mermaid 區塊")
begin, stop = (fences + [len(lines)] * 2)[:2]
check(begin + 1 < stop and lines[begin + 1] == "flowchart TD", begin + 1, "首行應為 flowchart TD")
header = [(i, s) for i, s in enumerate(lines[:begin]) if s]
check(header and re.fullmatch(r"# \S.* 流程圖", header[0][1]), header[0][0] if header else 1, "缺少流程圖標題")
check([s for _, s in header[1:]] == [MARK], header[1][0] if len(header) > 1 else 3, "產生標記錯誤")
notes = [(i, s) for i, s in enumerate(lines) if i > stop and s]
check(len(notes) > 1 and notes[0][1] == "## 原文沒寫清楚的地方", notes[0][0] if notes else stop + 1, "缺少疑義標題或內容")
for i, s in notes[1:]:
    check((len(notes) == 2 and s == "無") or re.match(r"(?:[-*+]|\d+\.)\s+\S", s), i, "請逐項列出疑義或寫「無」")
for i, s in enumerate(lines):
    match = re.fullmatch(SHAPES["decision"], s)
    check(not re.search(r"\{[^{}]*\}", match[2] if match else s), i, "殘留填位文字")
    if not s or not begin + 1 < i < stop: continue
    if s in STYLES:
        STYLES.remove(s)
    elif s == "end":
        if check(stack, i, "多餘的 end"): stack.pop()
    elif edge := re.fullmatch(rf"{ID}\s+-->(?:\|{TEXT}\|)?\s+{ID}", s):
        edges.append((i, *edge.groups()))
    elif node := next(((k, m[1]) for k, pat in SHAPES.items() if (m := re.fullmatch(pat, s))), None):
        kind, key = node
        check(key.lower() not in RESERVED and (key not in ("start", "finish") or key == kind), i, f"保留字 {key}")
        check(key not in nodes, i, f"重複宣告 {key}")
        nodes[key] = kind, i
        if kind == "group":
            stack.append(key)
        else:
            for group in stack: members[group].append(key)
    else:
        check(False, i, f"不符合範本語法、文字為空，或文字含有反引號或 <：{s}")
for group in stack: check(False, nodes[group][1], f"{group} 缺少 end")
check(not STYLES, stop, "缺少 " + "、".join(sorted(STYLES)))
check("start" in nodes, begin + 1, "缺少 start")
adj, outgoing = defaultdict(set), Counter()
for i, a, label, b in edges:
    for key in (a, b): check(key in nodes, i, f"未宣告 {key}")
    check(a != "finish", i, "finish 不可有出線")
    check(nodes.get(a, (None,))[0] != "decision" or label, i, f"{a} 的出線缺少條件")
    outgoing[a] += 1
    for source in members.get(a) or [a]:
        adj[source].add((members.get(b) or [b])[0])
seen, todo = set(), {"start"}
while todo:
    seen.update(todo)
    todo = {b for a in todo for b in adj[a]} - seen
for key, (kind, i) in nodes.items():
    if kind == "group":
        check(members[key], i, f"{key} 沒有節點")
    else:
        check(key in seen, i, f"從 start 無法到達 {key}")
        check(key == "finish" or outgoing[key], i, f"{key} 缺少出線")
        check(kind != "decision" or outgoing[key] >= 2, i, f"{key} 至少需要兩條出線")
counts = Counter(kind for kind, _ in nodes.values())
total = sum(counts[kind] for kind in ("step", "decision", "call"))
check(total <= 30, begin + 1, f"共 {total} 格，超過 30 格，請合併相連的步驟")
if errors:
    sys.exit("\n".join(f"第 {n} 行：{msg}" for n, msg in sorted(errors)))
print(json.dumps(dict(file=str(path), steps=counts["step"], decisions=counts["decision"], calls=counts["call"])))
