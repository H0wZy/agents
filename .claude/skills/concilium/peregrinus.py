"""Runs the peregrinus seat with no project context: empty folder, no CLAUDE.md, no git status, no tools.

A normal subagent would see the folder name and the last commits (tested 2026-12-22).
Usage: python peregrinus.py BRIEF.txt [SESSION_ID]   SESSION_ID continues the same seat in the cross-review.
Persona, model and effort come from the agent definition (agents/peregrinus.md).
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
brief = Path(sys.argv[1]).read_text(encoding="utf-8")
agent = Path.home() / ".claude/agents/peregrinus.md"
_, head, persona = agent.read_text(encoding="utf-8").split("---\n", 2)
field = lambda name: re.search(rf"^{name}: *(\S+)", head, re.M).group(1)

# Same folder every time: --resume only finds a session from the folder that created it
folder = Path(tempfile.gettempdir()) / "peregrinus"
folder.mkdir(exist_ok=True)
if any(folder.iterdir()):
    sys.exit(f"{folder} is not empty: the seat must not see any file")

cmd = [shutil.which("claude"), "-p", "--model", field("model"), "--effort", field("effort"), "--setting-sources", "",
       "--strict-mcp-config", "--tools", "", "--system-prompt", persona, "--output-format", "json"]
if len(sys.argv) > 2:
    cmd += ["--resume", sys.argv[2]]
run = subprocess.run(cmd, input=brief, cwd=folder, capture_output=True, text=True, encoding="utf-8", timeout=300)
if run.returncode:
    sys.exit(run.stderr or run.stdout)
out = json.loads(run.stdout)
out = out[-1] if isinstance(out, list) else out
if out.get("is_error"):
    sys.exit(out["result"])
print(out["result"], f"\nSESSION {out['session_id']}")
