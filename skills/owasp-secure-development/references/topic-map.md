# OWASP Cheat Sheet Series topic map

Use the [published index](https://cheatsheetseries.owasp.org/) to find these exact sheet titles and open the current page. This map is a selection aid, not a copy of OWASP's recommendations. Search the index for subjects not listed here. Prefer published pages when linking findings; the [source directory](https://github.com/OWASP/CheatSheetSeries/tree/master/cheatsheets) may change independently.

| Task or attack surface | Read these sheets |
| --- | --- |
| Login, account recovery, MFA, passkeys | Authentication; Authentication Patterns; Forgot Password; Multifactor Authentication; Passkey Security; Credential Stuffing Prevention; Password Storage |
| Access checks, admin actions, cross-user records | Authorization; Access Control; Insecure Direct Object Reference Prevention; Authorization Regression Testing; Business Logic Security |
| Organizations, tenants, shared infrastructure | Multi Tenant Security; Authorization; Secrets Management; Database Security |
| Cookies, refresh tokens, JWT, federation | Session Management; JSON Web Token; OAuth2; Cross-Site Request Forgery Prevention; Cookie Theft Mitigation |
| REST or GraphQL API | REST Security; REST Assessment; GraphQL; Input Validation; Mass Assignment; Error Handling |
| Forms, database queries, commands | Input Validation; SQL Injection Prevention; Query Parameterization; NoSQL Security; Injection Prevention; OS Command Injection Defense |
| Browser output and frontend code | Cross Site Scripting Prevention; DOM based XSS Prevention; Content Security Policy; React Security; Nextjs Security; JavaScript and TypeScript Security |
| Uploads, documents, and remote URLs | File Upload; Path Traversal Prevention; Server Side Request Forgery Prevention; Server Side Document and Media Rendering |
| Payments, reconciliation, event callbacks | Third Party Payment Gateway Integration; Webhook Security; Transaction Authorization; Business Logic Security; Logging |
| Email flows, links, redirects | Email Validation and Verification; Forgot Password; Unvalidated Redirects and Forwards; Cross-Site Request Forgery Prevention |
| Browser transport and headers | HTTP Headers; HTTP Strict Transport Security; Transport Layer Security; CORS Security; WebSocket Security |
| Stored secrets, encryption and key rotation | Secrets Management; Cryptographic Storage; Key Management; Password Storage |
| Containers, CI, dependencies, infrastructure | CI CD Security; GitHub Actions Security; Software Supply Chain Security; Vulnerable Dependency Management; Docker Security; Kubernetes Security; Infrastructure as Code Security |
| Audit trails, incident visibility, design | Logging; Error Handling; Threat Modeling; Abuse Case; Secure Code Review; Attack Surface Analysis |
| AI agents or retrieval features | AI Agent Security; LLM Prompt Injection Prevention; RAG Security; MCP Security; Secure AI Model Ops |
| Mobile clients | Mobile Application Security; MASVS index on the published site; Session Management; OAuth2 |

## Selecting and validating guidance

1. Search the official index for the sheet title; open the published page and the sections that apply. Different related sheets may qualify or refine a recommendation. For example, input validation does not replace output encoding, SQL query parameterization, or authorization.
2. Translate each relevant recommendation into an observable check at a specific code or configuration boundary. Record the deployed assumptions that cannot be verified locally, such as reverse proxy headers, secret stores, and callback registrations.
3. Verify fixes with negative cases that cross identities, tenants, roles, trust boundaries, or untrusted inputs. Check success paths too, so security enforcement does not break valid requests.
4. Treat published index additions and revisions as authoritative over this map. Link to the actual sheet consulted; do not assert that every item in this map applies to every project.
