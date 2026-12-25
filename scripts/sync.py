"""Checks the agents and skills of this repository against the ones installed on this machine.

Missing files are installed. Files that differ are only listed, unless a direction is given.

Usage: python scripts/sync.py          check and install what is missing
       python scripts/sync.py --push   also overwrite the machine with the repository
       python scripts/sync.py --pull   copy the machine's changes into the repository, then commit
"""
import argparse
import shutil
from pathlib import Path

HOME, REPO = Path.home(), Path(__file__).resolve().parent.parent
GAME = HOME / "projects/LeiDoCorreUE"
GAME_AGENTS = ["daedalus", "faber", "corvus", "lynx"]
SKILL = ".claude/skills/concilium"


def pairs():
    """Yields (file in the repository, file on this machine)."""
    for repo_file in sorted((REPO / ".claude/agents").glob("*.md")):
        base = GAME if repo_file.stem in GAME_AGENTS else HOME
        yield repo_file, base / ".claude/agents" / repo_file.name
    # Both sides, so that a file added to the skill on either one is seen.
    names = {path.relative_to(root / SKILL)
             for root in (REPO, HOME)
             for path in (root / SKILL).rglob("*")
             if path.is_file() and "__pycache__" not in path.parts}
    for name in sorted(names):
        yield REPO / SKILL / name, HOME / SKILL / name


def same(a, b):
    # The repository keeps LF, the machine may have CRLF.
    return a.read_bytes().replace(b"\r\n", b"\n") == b.read_bytes().replace(b"\r\n", b"\n")


def copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def main():
    parser = argparse.ArgumentParser(description="Verifica e instala os agentes e skills.")
    direction = parser.add_mutually_exclusive_group()
    direction.add_argument("--push", action="store_true", help="repositório -> máquina")
    direction.add_argument("--pull", action="store_true", help="máquina -> repositório")
    args = parser.parse_args()

    installed, updated, changed, skipped = [], [], [], []
    for repo_file, local_file in pairs():
        label = local_file.relative_to(HOME).as_posix()
        # Without the game's repository there is nowhere to install its agents.
        if local_file.is_relative_to(GAME) and not GAME.is_dir():
            skipped.append(label)
        elif not local_file.exists():
            if args.pull:
                skipped.append(label)
            else:
                copy(repo_file, local_file)
                installed.append(label)
        elif repo_file.exists() and same(repo_file, local_file):
            continue
        elif args.pull:
            copy(local_file, repo_file)
            updated.append(label)
        elif args.push and repo_file.exists():
            copy(repo_file, local_file)
            updated.append(label)
        else:
            changed.append(label if repo_file.exists() else f"{label} (só na máquina)")

    for title, labels in (("Instalados", installed), ("Atualizados", updated),
                          ("Com mudanças", changed), ("Ignorados", skipped)):
        if labels:
            print(f"{title} ({len(labels)}):", *labels, sep="\n  ")
    if changed:
        print("Use --push para aplicar o repositório na máquina ou --pull para trazer a máquina.")
    if not (installed or updated or changed or skipped):
        print("Já está tudo ok: agentes e skills instalados, sem mudanças.")
    elif not (installed or updated or changed):
        print("O restante já está ok, sem mudanças.")


if __name__ == "__main__":
    main()
