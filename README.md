# OWASP Secure Development for Codex

A reusable Codex skill and a read-only project review prompt based on the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/). The skill selects the relevant, current OWASP guidance for a project's actual attack surface and ties findings to code evidence and verification steps. It does not include or mirror the OWASP cheat sheets.

This is an independent project and is not affiliated with or endorsed by OWASP.

## Install locally

Clone the repository and copy its skill and prompt into your Codex directories:

```bash
git clone https://github.com/iamkabelomoobi/owasp-secure-development.git
cd owasp-secure-development
mkdir -p ~/.agents/skills ~/.codex/prompts
cp -R skills/owasp-secure-development ~/.agents/skills/
cp prompts/owasp-review.md ~/.codex/prompts/
```

Start a new Codex session after installing. Current Codex discovers user skills under `~/.agents/skills/`. The legacy custom-prompt feature loads Markdown files from `~/.codex/prompts/`.

## Review a project

From the project root, open Codex and invoke the review prompt:

```text
/prompts:owasp-review
/prompts:owasp-review apps/api authentication and tenant isolation
```

The prompt is read-only and uses the `$owasp-secure-development` skill. It reports confirmed findings with severity, file and line, abuse path, fix, verification step, and a link to the relevant published OWASP sheet. It distinguishes findings from unverified deployment risks. The official Codex command is `/prompts:owasp-review`; typing `/owasp-review` in the slash menu may help locate it. Codex custom prompts are deprecated, so you can also invoke the skill directly with `$owasp-secure-development` for new workflows.

## Files

- `skills/owasp-secure-development/SKILL.md`: selection and review workflow.
- `skills/owasp-secure-development/references/topic-map.md`: task-to-cheat-sheet map.
- `prompts/owasp-review.md`: local slash prompt that invokes the skill.

Review only repositories you own or are authorized to assess. OWASP guidance informs the review but is not a certification of security or compliance.
