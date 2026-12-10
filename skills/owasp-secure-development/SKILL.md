---
name: owasp-secure-development
description: Apply the OWASP Cheat Sheet Series to secure application design, implementation, code review, and remediation. Use for security reviews or security-sensitive changes involving authentication, authorization, tenant isolation, APIs, payments, uploads, webhooks, sessions, secrets, logging, deployment, and related application security controls.
---

# OWASP secure development

Use the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) as the source of topic-specific guidance. The [GitHub cheatsheets directory](https://github.com/OWASP/CheatSheetSeries/tree/master/cheatsheets) contains the working source; prefer the published site for reading and citations. Do not treat this skill as a frozen copy of the cheat sheets.

## Workflow

1. Establish the task and system boundary: application stack, exposed entry points, trust boundaries, identities, privileged actions, sensitive data, third-party services, and deployment environment. Inspect the actual code and configuration before claiming a control exists or is missing. For a narrow change, limit analysis to the feature and its adjacent security boundaries.
2. Open [references/topic-map.md](references/topic-map.md) to select relevant cheat sheets. Use the official site's index to discover additional sheets and check current wording. Read the specific sheet sections before recommending an exact control; prefer current official OWASP guidance to memories, snippets, or an old copy. When internet access is unavailable, say which checks rely on prior knowledge and avoid claiming current OWASP conformance.
3. Trace attacker-controlled input from entry point through validation, authentication, authorization, processing, storage, external calls, and output. Check that enforcement happens at the authoritative server or service boundary, including background jobs, GraphQL resolvers, webhooks, and public links. Distinguish identity checks from permission checks and tenant isolation.
4. For implementation, choose controls appropriate to the framework and threat. Preserve functional behavior, use maintained libraries and platform primitives, and test the security property at the bypass boundary. Examples: a second tenant cannot read a record; an unauthenticated request cannot invoke a mutation; a forged webhook is rejected; an invalid upload is not served. Avoid tests that only restate the implementation.
5. For review, report only findings supported by an observable path or configuration. Rank by exploitability and impact. Distinguish confirmed vulnerabilities from gaps that require deployment context or manual testing. Give file and line references, abuse scenario, recommended fix, and a verification step. If nothing is found, state coverage and material blind spots; do not imply a full audit.
6. Attribute recommendations to the relevant cheat sheet with its published URL. Record any important uncertainty, differences from the sheet, or compensating controls. OWASP is guidance, not automatic proof of compliance or a substitute for application-specific threat modeling.

## Review priorities

- **Identity and permissions:** Authentication lifecycle, session cookies and tokens, account recovery, role and object-level authorization, tenant separation, privileged operations, and fail-closed behavior.
- **Untrusted data:** Server-side validation, parameterized queries, context-aware output encoding, mass assignment, uploads, SSRF, redirect targets, and browser boundaries.
- **Integrations:** Webhook authenticity and replay handling, OAuth scopes, payment state transitions, third-party scripts, and secrets handling.
- **Operational controls:** Security logs without sensitive payloads, error disclosure, dependency and CI/CD risks, secure defaults, and regression tests.

Adapt these priorities to the actual attack surface; read only the sheets relevant to the task. For a NestJS/GraphQL/Next.js multi-tenant app, start with Authorization, Multi Tenant Security, GraphQL, Authentication, Session Management, Input Validation, and Secrets Management, then add topic-specific sheets for payments, webhooks, uploads, or frontend behavior.

## Deliverable

For a review, present a concise table of **severity | location | evidence and abuse path | fix | OWASP reference**, followed by tested coverage, unverified risks, and the next practical action. For a fix or feature, summarize the changed controls, the adversarial cases tested, and any remaining limitations. Use precise citations or direct links to the published sheets that actually informed the work.
