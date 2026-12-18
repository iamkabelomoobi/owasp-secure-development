# OWASP Secure Development

Portable Agent Skills-compatible security guidance for OpenCode, Claude Code, Codex and other coding agents. Based on the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/), this skill selects guidance for the actual attack surface and ties findings to code evidence and verification steps. It does not mirror the cheat sheets. This independent project is not endorsed by OWASP.

## Quick start

With Node.js and the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add iamkabelomoobi/owasp-secure-development
```

Select your agent and installation scope when prompted. Review third-party tooling before running it.

## Manual installation

Clone the repository and copy the entire `skills/owasp-secure-development` directory (including references) into the appropriate skills directory.

| Agent | Global directory | Project directory |
| --- | --- | --- |
| OpenCode | ~/.config/opencode/skills/ | .opencode/skills/ |
| Claude Code | ~/.claude/skills/ | .claude/skills/ |
| Codex | ~/.agents/skills/ | .agents/skills/ |
| Cursor | ~/.cursor/skills/ | .cursor/skills/ |
| GitHub Copilot | ~/.copilot/skills/ | .github/skills/ |

On Windows, ~ denotes your user home directory. Consult your installed agent version's documentation if discovery differs. For other agents, use their Agent Skills directory or explicitly provide SKILL.md and its references.

Alternatively, use the included Python 3 installer from the cloned repository:

```sh
python3 scripts/install.py --agent opencode
python3 scripts/install.py --agent claude-code
python3 scripts/install.py --agent codex
python3 scripts/install.py --agent codex --project /path/to/project
```

On Windows use `py -3` instead of `python3`. Existing installations are not overwritten. Restart your agent after installation.

## Review a project

Open your agent from the project root and request:

> Use the owasp-secure-development skill to perform a read-only security review of apps/api, focusing on authentication and tenant isolation. Do not modify files.

Codex supports explicit invocation with `$owasp-secure-development`; Claude Code supports `/owasp-secure-development`. OpenCode can discover and load the skill by name. For an optional OpenCode slash command, copy `commands/owasp-review.md` into `~/.config/opencode/commands/` or `.opencode/commands/`, then invoke `/owasp-review` with your scope.

Existing Codex users can still copy `prompts/owasp-review.md` into `~/.codex/prompts/` and use `/prompts:owasp-review` on versions supporting legacy custom prompts.

Reviews report confirmed findings with severity, file and line, abuse path, fix, verification step and OWASP reference. Unverified deployment risks are distinguished from confirmed findings.

## Repository layout

- `skills/owasp-secure-development/SKILL.md`: canonical skill.
- `skills/owasp-secure-development/references/topic-map.md`: guidance map.
- `commands/owasp-review.md`: optional OpenCode command.
- `prompts/owasp-review.md`: legacy Codex prompt.
- `scripts/install.py`: cross-platform installer.

## Compatibility references

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Codex skills](https://developers.openai.com/codex/skills)

Review only repositories you own or are authorized to assess. OWASP guidance is not a certification of security or compliance.
