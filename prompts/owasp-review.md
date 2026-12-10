---
description: Review the current codebase using the OWASP Cheat Sheet Series
argument-hint: "[scope, feature, or file paths]"
---

Use the $$owasp-secure-development skill to conduct a security review of the current repository.

Requested scope: $ARGUMENTS

If no scope was supplied, identify the application's main externally reachable paths and prioritize its highest-risk features. First read repository instructions and inspect the actual implementation and configuration. Map entry points, identities, trust boundaries, sensitive data, and relevant authorization checks. Choose the applicable OWASP Cheat Sheet Series topics from https://cheatsheetseries.owasp.org/ and read their current guidance before applying it.

Trace realistic abuse paths, including cross-user and cross-tenant access, privilege changes, authentication and session handling, untrusted input, database access, file uploads, third-party callbacks, secrets, and sensitive logging where applicable. Focus on issues supported by code or configuration evidence. Do not treat an unknown deployment setting as a confirmed vulnerability. Avoid active tests against production services.

This is a read-only review. Do not change files. Run safe local checks if they materially help verify a suspected issue. For each confirmed finding, report severity, file and line, the concrete abuse path, impact, the smallest practical fix, and a link to the relevant published OWASP cheat sheet. Separate unverified risks from findings. Finish with scope covered, checks performed, blind spots, and recommended remediation order. If no issues are found, state that without claiming the application is secure.
