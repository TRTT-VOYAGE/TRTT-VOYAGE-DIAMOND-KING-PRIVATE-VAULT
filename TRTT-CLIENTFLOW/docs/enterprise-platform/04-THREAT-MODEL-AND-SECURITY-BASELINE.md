# Threat Model and Security Baseline

**Status:** Initial threat-model checklist; specialist review required.  
**Implementation and security testing:** NOT TESTED.

## Assets to protect

Workspace records, customer/contact data, sales opportunities, invoices, financial records, attachments, credentials, sessions, API credentials, audit records, backups and integration tokens.

## Trust boundaries

1. Browser/mobile client to application API.
2. Application API to database and object storage.
3. Background worker to queued jobs.
4. Product module to another product through API/event contracts.
5. Platform to external providers.
6. Administrator/operator to tenant data and production controls.
7. Backup/restore environment to production data.

## Threat scenarios and required controls

| Threat | Minimum control | Required evidence |
|---|---|---|
| Cross-tenant IDOR | Server-side workspace scope on every query and object access | Automated negative tests |
| Privilege escalation | Deny-by-default permissions and server-side role checks | Role matrix tests |
| Session theft | Secure cookie/session settings, expiry, revocation, MFA-ready design | Session tests and review |
| Injection/XSS | Contextual output encoding, parameterized data access, safe DOM | Static review and hostile-input tests |
| CSRF | Appropriate anti-CSRF controls for cookie-authenticated mutations | Security tests |
| Brute force/abuse | Rate limits, lockout/risk controls and monitoring | Rate-limit tests |
| Malicious import | File/type/size validation, parser isolation, preview and rollback | Malformed-file tests |
| Attachment leakage | Authorization on download and signed URL scope/expiry | Cross-tenant attachment tests |
| Secret leakage | Secret manager, redaction and no secrets in repo/client/logs | Secret scanning and review |
| Queue context confusion | Workspace and actor context bound to job; re-authorize at execution | Worker isolation tests |
| Supply-chain compromise | Pinned dependencies, provenance, vulnerability review and update policy | SBOM and dependency report |
| Unsafe AI action | Permission-filtered context and human approval for consequential actions | Policy and audit tests |

## Security baseline

- TLS in transit and encryption at rest where supported by selected infrastructure.
- Password hashing using a maintained, appropriate password-hashing scheme if passwords are stored.
- Least privilege for users, services, database roles and operators.
- Secure session rotation, revocation and recovery.
- Input validation at trust boundaries; output encoding at render boundaries.
- Parameterized database queries.
- Content Security Policy and secure headers after deployment architecture is selected.
- Audit sensitive actions without logging secrets or unnecessary personal data.
- Backup encryption, access control, retention and restore drills.
- Vulnerability disclosure and incident response process before public launch.

## Privacy baseline

Collect the minimum data needed for a documented purpose. Define retention, access, correction, export and deletion. Do not place customer data in public issue reports, analytics, AI prompts or test fixtures without an approved lawful basis and safeguards.

## Release blockers

Any confirmed cross-tenant access, authentication bypass, secret exposure, unauthorized financial action, unreviewed critical dependency vulnerability or unbounded export blocks release. Unknown or untested controls remain NOT TESTED, never PASS.

**Truth status:** threat-model plan only; no penetration test, security certification or compliance audit has occurred.