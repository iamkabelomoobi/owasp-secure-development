"""Validate the portable skill package using only the standard library."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / "skills/owasp-secure-development"
body = (skill / "SKILL.md").read_text(encoding="utf-8")
match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", body, re.S)
if not match:
    raise SystemExit("Missing YAML frontmatter")
if not re.search(r"^name:\s*owasp-secure-development\s*$", match[1], re.M):
    raise SystemExit("Invalid skill name")
if not re.search(r"^description:\s*\S", match[1], re.M):
    raise SystemExit("Missing description")
if not (skill / "references/topic-map.md").is_file():
    raise SystemExit("Missing topic map")
print("Skill package structure validated")
