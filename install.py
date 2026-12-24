#!/usr/bin/env python3
"""Install the govt-it-exam-prep skill into the skills folder of an AI coding agent.

Run it from a clone of this repo (Python 3, standard library only, works on macOS, Linux and Windows):

  python3 install.py --target claude                  # Claude Code, all projects   ~/.claude/skills/
  python3 install.py --target antigravity             # Google Antigravity, global  ~/.gemini/config/skills/
  python3 install.py --target agents                  # shared Agent Skills folder  ~/.agents/skills/
  python3 install.py --target claude --project DIR    # one project only: DIR/.claude/skills/ (or DIR/.agents/skills/)
  python3 install.py --target all                     # every target above (global)
  python3 install.py --target claude --uninstall      # remove it again

Running it again replaces the installed copy, which is how you update after `git pull`.
"""
import argparse, shutil, sys
from pathlib import Path

NAME = "govt-it-exam-prep"
SRC = Path(__file__).resolve().parent / "skills" / NAME
HOME = Path.home()
GLOBAL = {
    "claude": HOME / ".claude" / "skills",
    "antigravity": HOME / ".gemini" / "config" / "skills",
    "agents": HOME / ".agents" / "skills",
}
PROJECT = {"claude": Path(".claude") / "skills", "antigravity": Path(".agents") / "skills", "agents": Path(".agents") / "skills"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--target", required=True, choices=[*GLOBAL, "all"])
    ap.add_argument("--project", help="install into this project folder instead of the user-wide folder")
    ap.add_argument("--uninstall", action="store_true")
    args = ap.parse_args()
    if not (SRC / "SKILL.md").is_file():
        print(f"Cannot find {SRC / 'SKILL.md'}; run this script from a full clone of the repo.", file=sys.stderr)
        return 1

    targets = list(GLOBAL) if args.target == "all" else [args.target]
    dirs = []
    for t in targets:
        base = Path(args.project).expanduser().resolve() / PROJECT[t] if args.project else GLOBAL[t]
        if base not in dirs:
            dirs.append(base)
    for base in dirs:
        dest = base / NAME
        if dest.exists():
            shutil.rmtree(dest)
        if args.uninstall:
            print(f"removed {dest}")
            continue
        base.mkdir(parents=True, exist_ok=True)
        shutil.copytree(SRC, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        print(f"installed {dest}")
    if not args.uninstall:
        print("Start a new agent session so it loads the skill (in Claude Code, /reload-skills also works).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
