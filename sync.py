"""Copies the agents in use on this machine into this repository. Run it after changing an agent, then commit.

Usage: python sync.py
"""
import shutil
from pathlib import Path

HOME, REPO = Path.home(), Path(__file__).parent
GLOBAL = HOME / ".claude/agents"
GAME = HOME / "projects/LeiDoCorreUE/.claude/agents"
AGENTS = {
    GLOBAL: ["ira-domini", "artifex", "vulcanus", "velox", "argus", "pygmalion",
             "numa", "cato", "agrippa", "janus", "peregrinus"],
    GAME: ["daedalus", "faber", "corvus", "lynx"],
}

target = REPO / ".claude/agents"
target.mkdir(parents=True, exist_ok=True)
for source, names in AGENTS.items():
    for name in names:
        shutil.copyfile(source / f"{name}.md", target / f"{name}.md")
shutil.copytree(HOME / ".claude/skills/concilium", REPO / ".claude/skills/concilium",
                dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
print(sum(map(len, AGENTS.values())), "agents and the concilium skill copied")
