"""Install the canonical skill without overwriting existing installations."""
import argparse
import shutil
import tempfile
import filecmp
from pathlib import Path

PATHS = {
    "opencode": (".config/opencode/skills", ".opencode/skills"),
    "claude-code": (".claude/skills", ".claude/skills"),
    "codex": (".agents/skills", ".agents/skills"),
    "cursor": (".cursor/skills", ".cursor/skills"),
    "copilot": (".copilot/skills", ".github/skills"),
}
NAME = "owasp-secure-development"

def safe_parent(root, relative):
    parent = root
    for component in Path(relative).parts:
        parent = parent / component
        if parent.is_symlink() or parent.resolve() != parent:
            raise ValueError(f"Unsafe installation path: {parent}")
        parent.mkdir(exist_ok=True)
    return parent

def identical(source, destination):
    if destination.is_symlink() or not destination.is_dir():
        return False
    expected = {p.relative_to(source) for p in source.rglob("*")}
    actual = {p.relative_to(destination) for p in destination.rglob("*")}
    return expected == actual and all(
        not (destination / p).is_symlink()
        and ((destination / p).is_dir() if (source / p).is_dir()
             else (destination / p).is_file() and filecmp.cmp(source / p, destination / p, shallow=False))
        for p in expected
    )

def install(source, root, relative):
    parent = safe_parent(root.resolve(), relative)
    destination = parent / NAME
    if destination.exists() or destination.is_symlink():
        if identical(source, destination):
            return destination
        raise ValueError(f"Existing installation differs: {destination}")
    with tempfile.TemporaryDirectory(prefix=".owasp-stage-", dir=parent) as staging:
        staged = Path(staging) / NAME
        shutil.copytree(source, staged)
        try:
            staged.rename(destination)
        except OSError:
            if not identical(source, destination):
                raise
    return destination

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=PATHS, required=True)
    parser.add_argument("--project", type=Path, help="Install into an existing project")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "skills" / NAME
    root = args.project.resolve() if args.project else Path.home()
    if not root.is_dir():
        parser.error("Project directory must exist")
    if not (source / "SKILL.md").is_file() or not (source / "references/topic-map.md").is_file():
        parser.error("Canonical skill or reference is missing")
    try:
        destination = install(source, root, PATHS[args.agent][int(args.project is not None)])
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Installed: {destination}")

if __name__ == "__main__":
    main()
