# /// script
# requires-python = ">=3.11"
# dependencies = ["psutil==7.2.2"]
# ///

import hashlib, json, re, shutil, subprocess, sys, tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import suppress
from itertools import product
from pathlib import Path
from uuid import uuid4

import psutil

def check(ok, message):
    if not ok:
        sys.exit(message)

def codex_args(executable):
    # 保留使用者的模型與 Windows 沙箱設定，避免所有指令被擋。
    # 停用 apps、plugins 和所有 MCP server，讓案例無法透過它們連到外部服務。
    disable = ["--disable", "apps", "--disable", "plugins"]
    try:
        result = subprocess.run([executable, "mcp", "list", "--json", *disable],
                                capture_output=True, encoding="utf-8", timeout=30)
        check(result.returncode == 0, f"查詢 Codex MCP server 失敗：{result.stderr.strip() or result.returncode}")
        servers = json.loads(result.stdout)
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"查詢 Codex MCP server 失敗：{exc}")
    check(isinstance(servers, list) and all(isinstance(s, dict) and isinstance(s.get("name"), str)
          and s["name"].strip() for s in servers), "無法辨識 Codex MCP server 清單，已停止執行。")
    args = "exec --json --ephemeral --skip-git-repo-check -s workspace-write".split()
    args += ["-c", 'approval_policy="never"', *disable]
    for server in servers:
        args += ["-c", f"mcp_servers.{server['name']}.enabled=false"]
    return args

def validate(data):
    fields = ("target", "agents", "runs", "cases")
    check(isinstance(data, dict) and set(fields) <= data.keys(), "案例檔要有 target、agents、runs 和 cases。")
    target, agents, runs, cases = (data[k] for k in fields)
    check(isinstance(target, str) and target.strip() and Path(target).name == target and target != "..",
          "target 請填 Skill 名稱。")
    check(type(runs) is int and runs > 0, "runs 請填正整數。")
    check(isinstance(agents, list) and agents, "agents 請至少列出一個 AI。")
    for a in agents:
        check(isinstance(a, str) and re.fullmatch(r"(claude|codex)(:\S+)?", a),
              "agents 請列出 claude 或 codex，可在冒號後加上模型名稱。")
    check(isinstance(cases, list) and cases, "cases 請至少填一個案例。")
    ids = set()
    for c in cases:
        check(isinstance(c, dict) and all(isinstance(c.get(k), str) for k in ("id", "prompt", "expected")),
              "每個案例都要有字串 id、prompt 和 expected。")
        check(re.fullmatch(r"[A-Za-z0-9_-]+", c["id"]) and c["id"] not in ids,
              "案例 id 不可重複，只能用英文字母、數字、- 和 _。")
        ids.add(c["id"])
        check(isinstance(c.get("should_trigger"), bool), "每個案例的 should_trigger 請填 true 或 false。")
    check(skills.is_dir(), f"找不到 skills 資料夾：{skills}")
    check(not output.exists() or (output.is_dir() and not any(output.iterdir())), "結果請放在新的或空的資料夾。")
    for base in (".claude", ".agents"):
        path = Path.home() / base / "skills" / target
        check(not path.exists(), f"{path} 已存在，可能混入其他版本。")
    for cli in {a.partition(":")[0] for a in agents}:
        executable = shutil.which(cli)
        check(executable, f"找不到 {cli}，請確認已安裝且能從命令列執行。")
        commands[cli] = [executable]
        if cli == "codex":
            commands[cli] += codex_args(executable)
    return target, agents, runs, cases

def snapshot(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).digest()
            for p in root.rglob("*") if not p.is_symlink() and p.is_file()}

def parse(log, cli):
    loaded, reply, blocked, reason = [], "", [], ""
    command_succeeded = False
    paths = re.compile(r"(?<![\w.-])skills[\\/]+([^\\/\s]+)[\\/]+SKILL\.md(?![\w.-])")
    with log.open(encoding="utf-8") as lines:
        for line in lines:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            match cli, event:
                case "claude", {"type": "assistant", "message": {"content": blocks}}:
                    for block in blocks:
                        match block:
                            case {"type": "tool_use", "name": "Skill", "input": {"skill": name}}:
                                loaded.append(name)
                            case {"type": "tool_use", "name": "Read", "input": {"file_path": path}}:
                                loaded.extend(m[1] for m in paths.finditer(path) if m.end() == len(path))
                case "claude", {"type": "result"}:
                    for denial in event.get("permission_denials", []):
                        path = denial.get("tool_input", {}).get("file_path", "")
                        blocked.append(f"{denial['tool_name']} {path}".strip())
                    if event.get("is_error") is False:
                        reply = event.get("result", "")
                case "codex", {"type": "item.completed", "item": {"type": "command_execution"} as item}:
                    loaded.extend(paths.findall(item.get("command", "")))
                    # 迴圈組出的路徑不會完整出現在命令中，改用輸出中各 Skill 獨有的末行補判。
                    text = item.get("aggregated_output") or ""
                    loaded.extend(name for name, last in names.items() if last and last in text)
                    command_succeeded |= item.get("exit_code") == 0
                case "codex", {"type": "item.completed", "item": {"type": "agent_message", "text": text}}:
                    reply = text
                case "codex", {"type": "turn.failed"}:
                    reason = "對話失敗。"
    if cli == "codex":
        with log.with_name("stderr.txt").open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if "rejected" in line:
                    blocked.append(re.sub(r"^\d{4}-\d{2}-\d{2}T\S+\s+", "", line.strip())[:200])
                if "blocked by policy" in line and not command_succeeded:
                    reason = "所有指令都被執行環境擋下。"
    return list(dict.fromkeys(n for n in loaded if n in names)), reply or "", list(dict.fromkeys(blocked)), reason

def execute(cli, model, prompt, work, folder):
    if cli == "claude":
        args = ("-p --output-format stream-json --verbose --max-turns 30 --no-session-persistence "
                "--permission-mode acceptEdits --strict-mcp-config --disallowedTools Bash,PowerShell,Agent,Workflow").split()
        if model:
            args += ["--model", model]
    else:
        args = (["-m", model] if model else []) + ["-"]
    log = folder / "transcript.jsonl"
    with (tempfile.TemporaryFile() as src, log.open("wb") as out, (folder / "stderr.txt").open("wb") as err):
        src.write(prompt.encode("utf-8"))
        src.seek(0)
        with subprocess.Popen([*commands[cli], *args], cwd=work, stdin=src, stdout=out, stderr=err) as proc:
            try:
                code = proc.wait(timeout=600)
                return f"程式結束碼為 {code}。" if code else ""
            except subprocess.TimeoutExpired:
                with suppress(psutil.Error):
                    for child in reversed(psutil.Process(proc.pid).children(recursive=True)):
                        with suppress(psutil.Error):
                            child.kill()
                proc.kill()
                return "執行超過 600 秒。"

def run(job):
    case, agent, number = job
    cli, _, model = agent.partition(":")
    label = re.sub(r"[^A-Za-z0-9._-]", "-", agent)
    folder = output / f"{label}-{case['id']}-{number}"
    row = dict(case=case["id"], agent=agent, run=number, valid=False, reason="",
               loaded=[], blocked=[], changed=[], deleted=[], folder=folder.name)
    try:
        files = folder / "files"
        files.mkdir(parents=True)
        (folder / "reply.md").touch()
        # 不用 TemporaryDirectory：它在 Windows 會限制權限，使腳本讀不到 Codex 沙箱帳號建立的檔案。
        work = Path(tempfile.gettempdir()) / f"work-{uuid4().hex}"
        work.mkdir()
        try:
            if any((p / ".git").exists() for p in work.parents):
                raise ValueError("系統暫存目錄在 Git 專案內。")
            if fixture.is_dir():
                shutil.copytree(fixture, work, dirs_exist_ok=True)
            base = ".claude" if cli == "claude" else ".agents"
            shutil.copytree(skills, work / base / "skills", dirs_exist_ok=True)
            before = snapshot(work)
            reason = execute(cli, model, case["prompt"], work, folder)
            row["loaded"], reply, row["blocked"], log_reason = parse(folder / "transcript.jsonl", cli)
            (folder / "reply.md").write_text(reply, encoding="utf-8")
            after = snapshot(work)
            row["deleted"] = sorted(before.keys() - after.keys())
            row["changed"] = sorted(p for p in after if before.get(p) != after[p])
            for p in row["changed"]:
                (files / p).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(work / p, files / p)
            row["reason"] = log_reason or reason or ("" if reply.strip() else "沒有最後回覆。")
        finally:
            shutil.rmtree(work, ignore_errors=True)
        row["valid"] = not row["reason"]
    except Exception as exc:
        row["reason"] = f"這次執行失敗：{exc}"
    return row

if __name__ == "__main__":
    check(len(sys.argv) == 4, "請依序提供案例檔、skills 資料夾和結果資料夾的完整路徑。")
    source, skills, output = map(Path, sys.argv[1:])
    fixture, commands = source.parent / "fixture", {}
    try:
        target, agents, runs, cases = validate(json.loads(source.read_text(encoding="utf-8-sig")))
        names = {p.parent.name: p.read_text(encoding="utf-8-sig").rstrip().rpartition("\n")[2].strip()
                 for p in skills.glob("*/SKILL.md") if p.is_file()}
        frequencies = Counter(names.values())
        names = {name: last if frequencies[last] == 1 else "" for name, last in names.items()}
        output.mkdir(parents=True, exist_ok=True)
        counts = {c["id"]: {a: dict(should_trigger=c["should_trigger"], triggered=0, valid=0, invalid=0, blocked=0)
                            for a in agents} for c in cases}
        with ThreadPoolExecutor(max_workers=8) as pool:
            rows = list(pool.map(run, product(cases, agents, range(1, runs + 1))))
        for row in rows:
            count = counts[row["case"]][row["agent"]]
            count["valid" if row["valid"] else "invalid"] += 1
            count["triggered"] += row["valid"] and target in row["loaded"]
            count["blocked"] += row["valid"] and bool(row["blocked"])
        summary = dict(target=target, counts=counts, runs=rows)
        (output / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(counts, indent=2))
    except (OSError, ValueError) as exc:
        sys.exit(f"請檢查檔案路徑、權限和案例的 JSON 格式：{exc}")
