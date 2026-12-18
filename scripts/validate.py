"""Validate the portable skill package."""
from pathlib import Path
import re
import yaml

def validate_frontmatter(body):
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", body, re.S)
    if not match:
        raise ValueError("Missing YAML frontmatter")
    try:
        metadata = yaml.safe_load(match[1])
    except yaml.YAMLError as exc:
        raise ValueError("Invalid YAML frontmatter") from exc
    if not isinstance(metadata, dict) or metadata.get("name") != "owasp-secure-development":
        raise ValueError("Invalid skill name")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("Invalid skill description")

def main():
    skill = Path(__file__).resolve().parents[1] / "skills/owasp-secure-development"
    try:
        validate_frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    if not (skill / "references/topic-map.md").is_file():
        raise SystemExit("Missing topic map")
    print("Skill package structure validated")

if __name__ == "__main__":
    main()
