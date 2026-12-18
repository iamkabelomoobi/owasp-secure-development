"""Install the canonical skill without overwriting existing installations."""
import argparse
import shutil
from pathlib import Path

PATHS = {
    "opencode": (".config/opencode/skills", ".opencode/skills"),
    "claude-code": (".claude/skills", ".claude/skills"),
    "codex": (".agents/skills", ".agents/skills"),
    "cursor": (".cursor/skills", ".cursor/skills"),
    "copilot": (".copilot/skills", ".github/skills"),
}
NAME = "owasp-secure-development"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=PATHS, required=True)
    parser.add_argument("--project", type=Path, help="Install into an existing project")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "skills" / NAME
    root = args.project.resolve() if args.project else Path.home()
    if not root.is_dir():
        parser.error("Project directory must exist")
    destination = root / PATHS[args.agent][int(args.project is not None)] / NAME
    if destination.exists() or destination.is_symlink():
        parser.error(f"Already installed: {destination}; remove or back up before reinstalling")
    if not (source / "SKILL.md").is_file() or not (source / "references/topic-map.md").is_file():
        parser.error("Canonical skill or reference is missing")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination)
    print(f"Installed: {destination}")

if __name__ == "__main__":
    main()
