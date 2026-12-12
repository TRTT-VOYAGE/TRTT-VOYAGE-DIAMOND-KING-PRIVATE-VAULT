# TRTT-CLIENTFLOW — Master Product & Platform Blueprint v2

**Status:** CONSOLIDATED MASTER BLUEPRINT — OWNER REVIEW REQUIRED  
**Owner:** Abu Taher · TRTT-VOYAGE  
**Prepared:** 2026-12-12  
**Location:** Diamond King Private Vault

> **Truth boundary:** The inspected public product repository currently exposes only a minimal README (“TRTT CLIENTFLOW”). This document is a proposal, not proof of implementation, customer research, market validation, tests, or deployment. “Best in Bangladesh” is an ambition to earn, not a verified market position.

## 1. Product north star

TRTT-CLIENTFLOW is proposed as a premium, modular **Client & Business Operations Platform**, not merely a contact list or basic CRM.

**Discover → Capture → Qualify → Propose → Win → Deliver → Support → Retain → Understand**

Every menu should be a real software workspace. Every active button must have a defined action, permission, validation, result, loading/error/success states, accessibility behavior, and test evidence. No decorative or fake controls.

**Promise:** Every client, opportunity, commitment, and next action — connected, visible, and under the business owner's control.

Build toward competing on reliability, clarity, depth, trust, and value in Bangladesh first, with international readiness later. Validate actual users before locking the first market segment.

## 2. Governing rules

Follow TheRules: https://github.com/TRTT-VOYAGE/TheRules
- Truth before hype; code and evidence before claims.
- Human leads; AI assists; GitHub proves.
- Owner reviews and merges PRs; assistant never merges.
- Free-first evaluation; no paid services or financial commitments without explicit approval.
- Never exploit customers or hide charges; clear limits, export rights, and cancellation.
- Privacy by default, least privilege, tenant isolation, and data minimisation.
- Preserve history, provenance, licenses, and third-party notices.
- No fake buttons, fake integrations, demo data presented as real, or unsupported security/compliance claims.

Reference documents:
- Design system: https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/design-system/MASTER.md
- Ideas archive: https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/IDEAS-AND-KNOWLEDGE-ARCHIVE.md
- Third-party provenance: https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/THIRD-PARTY-PROVENANCE-AND-DEPENDENCY-REGISTER.md

## 3. Bangladesh-first audience hypotheses

Potential initial segments, not yet validated:
1. Freelancers and independent professionals.
2. Small service businesses.
3. Digital, creative, and marketing agencies.
4. Consultants and training providers.
5. Growing SMEs.

Experience requirements to validate:
- Bangla-first onboarding/help with English available.
- Familiar local business workflows, validated with users.
- Phone-first responsive experience for Android.
- Local date/time/phone/address and configurable currency.
- Low-bandwidth performance, resilient forms, clear save status.
- Low-cost entry only after infrastructure and support costs are understood.

Do not assume all Bangladeshi businesses share one workflow.

## 4. Modular product workspaces

### 4.1 Dashboard — Business Control Room
Overview KPIs with source drill-down; My Day; Business Pulse; actionable alerts; recent activity; quick-create; saved views. Each metric must show definition, period, source, and empty state. Sample data must be labelled DEMO.

### 4.2 Client Intelligence — Customer 360
Client directory; client profile; people/organisations; relationship timeline; notes and activities; access-controlled documents; duplicate review; data quality; privacy requests; export/correction/deletion workflows. Collect no sensitive personal data without defined need and lawful basis.

### 4.3 Sales & Revenue Studio — Lead to Customer
Lead inbox; configurable pipeline; opportunity workspace; follow-ups; activity log; proposal/quote register; win/loss review; explainable revenue forecasts. No scraping, spam, or unapproved outbound campaigns.

### 4.4 Project & Delivery Operations — Promise to Completion
Project portfolio; project workspace; milestones; deliverables; task manager; workload view when data is reliable; client handover; change requests and approvals. Full ERP, payroll, timesheets, and advanced scheduling are later decisions.

### 4.5 Support & Client Success — Keep the Promise
Support inbox; ticket workspace; service history; feedback; renewal reminders; retention indicators. Email, WhatsApp, Telegram, and social inbox integrations remain unapproved until terms, cost, permissions, privacy, and failure handling are reviewed.

### 4.6 Business Intelligence — Reports & Decisions
Leads by source/stage; pipeline by period; win/loss reasons; overdue follow-ups; project delivery; support volume/resolution; retention indicators; data quality. Every report needs metric definitions, filters, time zone, last-updated time, and record counts. Drill-down must enforce permissions. Actuals, estimates, forecasts, and sample data must be distinct.

### 4.7 Automation & AI Workshop — later and approval-gated
Future candidates: reminders, task rules, lead assignment suggestions, duplicate assistance, draft summaries, workflow templates, permission-filtered AI search. Disabled until implemented and tested. Human approval before external messages, financial changes, deletion, or commitments. Show source records; log outcomes safely; support rate limits, retries, idempotency, cancellation, and emergency disable. No customer data sharing with AI providers without informed permission and reviewed legal basis.

### 4.8 Workspace & Administration
Workspace profile; members/invitations/roles; teams; custom fields/tags/stages; import/export; audit log; privacy/retention/deletion; language/time-zone/date/currency; integration registry; plan/usage only after a real billing model exists.

## 5. Navigation and button contract

| Menu | Required real actions |
|---|---|
| Dashboard | Open KPI source, filter, quick-create, save view |
| Clients | Create, search, view, edit, archive, export |
| Sales | Create lead, update stage, assign, record outcome |
| Projects | Create project, milestone, task, handover |
| Tasks | Assign, schedule, complete, filter |
| Support | Open case, assign, log response, resolve |
| Reports | Filter, drill down, export |
| Automation | Inspect rules/runs; enable/disable approved rule |
| Workspace | Manage permitted members, roles, preferences, data controls |
| Help | Search product guide; use verified support route |

For every button record: action ID, purpose, permitted roles, validation/confirmation, exact state change, loading/success/empty/error states, retry/idempotency, audit event, keyboard/screen-reader/mobile behavior, and test evidence. A button without an implemented action must not appear active; planned items are labelled and non-actionable or omitted.

## 6. Shared platform foundation

Identity/authentication; workspace/tenant service; server-side authorization; canonical client/activity domain; deterministic workflow engine; isolated file/document service; in-app notifications first; permission-filtered search; audit/observability; safe import/export; later API/webhook registry; feature flags. Build shared foundations once, not disconnected mini-apps.

## 7. Conceptual data model

Workspace, User, Membership, Team, Client, Contact, Lead, Opportunity, PipelineStage, Activity, Task, Project, Milestone, SupportCase, Attachment, CustomField, ConsentRecord, AuditEvent, IntegrationConnection, AutomationRule, AutomationRun.

Every record needs appropriate workspace scope, stable IDs, timestamps, retention/deletion semantics, uniqueness, indexes, foreign keys, migration strategy, and auditability. Final schema waits for source audit.

## 8. Security, privacy, trust

Before real customer data:
- Threat-model authentication, sessions, tenant isolation, invitations, roles, imports, exports, attachments, search, APIs, webhooks, and integrations.
- Enforce tenant scope server-side; test cross-tenant attempts through IDs, filters, exports, and URLs.
- Least privilege, secure sessions, relevant CSRF protections, validation, output encoding, rate limits.
- Secrets never in Git, logs, screenshots, or client bundles.
- Define backup/restore, retention, deletion, incident response, and disaster recovery.
- Minimise data; define purpose, lawful basis, retention, and access/correction/export/deletion processes.
- Review GDPR obligations for EU users and applicable Bangladesh requirements with qualified professionals. No compliance claim is made.
- Review vendors, subprocessors, data location, transfers, and contracts.
- Use synthetic development/test data.

## 9. Design and localisation

Follow TheRules Design System Master; do not create a competing palette.
- Royal Navy #11152D; Deep Canvas #0B0E1C; Peace White #FFFFFF; Primary Text #F7F8FF.
- Diamond Royal Purple #7851A9; Ashes Sky Blue #87CEEB; rose #E8A0BF / #C98AA7; Original Diamond Rose #E98BAF; Royal Gold #D6A542.
- Cyber Cyan #67E8F9 for links/focus; green only for verified success; Crown Gold #FFD700 sparingly.
- Space Grotesk display and DM Sans body, subject to font provenance/runtime verification.
- Verify 360, 390, 768, 1024, 1440px; no unintended horizontal overflow; 44×44px target controls; visible focus; semantic labels; keyboard navigation; contrast; reduced motion; readable Bangla/English labels; empty/loading/error/success/offline/permission-denied states.
- Use TheRules official 10-language standard as reference. Exact CLIENTFLOW launch languages and translation QA remain OPEN; Bangla and English are initial discovery candidates.

## 10. Technology and integration decision gates

No framework, database, hosting, payment provider, or integration is selected. First inspect the complete product repository, branches, history, license, dependencies, workflows, Pages configuration, code, and deployment settings read-only. Compare maintainability, cost, security, tenant isolation, accessibility, low-bandwidth performance, testing, observability, backups, portability, licensing, and Bangladesh/EU requirements. Prefer the smallest complete architecture; no paid commitment without separate approval.

No integration is approved. Future candidates: CSV, email/calendar, WhatsApp/Telegram, accounting, payments, webhooks, AI. Record upstream URL/version/license, data exchanged, scopes, cost, data location, terms, security review, failure modes, and tests for each. Existing repositories/accounts are not automatic permission to reuse.

## 11. Fair business model

Low-price ambition is recorded; no price or paid tier is validated. Research a useful free/low-cost starter and transparent paid upgrades only where usage, collaboration, storage, or support creates real cost. Clear limits, no surprise overages, no dark patterns, fair cancellation, and customer export. Publish pricing only after infrastructure/support costs, taxes, payment fees, and customer research are understood.

## 12. Delivery roadmap

| Phase | Work | Exit evidence |
|---|---|---|
| 0 | Owner discovery: purpose, segment, first workflow, languages, cost ceiling | Approved brief |
| 1 | Read-only source/history/license/dependency/workflow audit | Dated technical inventory |
| 2 | Bangladesh user research and workflow mapping | Research notes and validated priority |
| 3 | UX prototype and accessibility review | Owner-reviewed prototype |
| 4 | Domain/tenant model, threat model, ADRs, cost model | Approved architecture |
| 5 | Identity, isolation, roles, audit, migrations | Negative access tests pass |
| 6 | Client directory/profile/timeline | Client journey tests |
| 7 | Leads/pipeline/follow-ups/proposal register | Lead-to-win tests |
| 8 | Projects/tasks/milestones/support | Delivery/support tests |
| 9 | Reports, KPI definitions, drill-down, exports | Metric reconciliation/access tests |
| 10 | Security/privacy/accessibility/recovery/performance/cost | Evidence pack and Owner release approval |
| 11 | Controlled launch and monitoring | Live verification/rollback readiness |
| 12 | Automation/integrations/advanced analytics/languages | Separate approval |

No calendar estimate or launch date before discovery and source audit.

## 13. Quality gates

Every feature needs user story/acceptance criteria; permission matrix/tenant boundary; validation/migration behavior; risk-appropriate automated tests; keyboard/screen-reader/mobile verification; loading/empty/error/retry/destructive states; audit/observability; security/privacy review; documentation; and PR/commit read-back evidence.

Release gates: Owner scope approval; provenance; architecture/data boundaries; authentication/authorization; privacy/data lifecycle; functional correctness; accessibility/responsiveness; security/dependencies; backup/recovery/observability/cost; Owner release approval and live verification.

Use PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED / TODO precisely. A PR merge is not a production release; a deployment URL is not proof of working behavior.

## 14. Risks and non-goals

Risks: premature scope expansion, tenant leakage, hidden costs, poor adoption, fake controls, AI errors, unclear third-party rights, inaccurate reports, compliance overclaim. Controls: validate one workflow first; adversarial isolation tests; cost model; Bangla/phone-first research; button contract; human approval; provenance review; metric reconciliation; qualified legal review.

First-release non-goals unless explicitly changed: full ERP/inventory/procurement/payroll/accounting; bulk marketing; autonomous client messaging/record changes; native apps before responsive web validation; franchise/white-label; multi-country tax/payment logic; unverified integrations/paid dependencies; public launch with real customer data before security/privacy/recovery gates.

## 15. Owner decision register

| ID | Decision | Status |
|---|---|---|
| D-01 | Confirm Client & Business Operations Platform direction | OPEN — proposed |
| D-02 | First target segment/vertical | OPEN |
| D-03 | Single-user or multi-user first release | OPEN |
| D-04 | First must-win workflow | OPEN |
| D-05 | Launch languages / 10-language standard alignment | OPEN |
| D-06 | Free-first operating cost ceiling / paid services | OPEN |
| D-07 | Standalone product or TRTT SaaS module | OPEN |
| D-08 | Real customer data in first release? | OPEN |
| D-09 | Bangladesh-first launch and research cohort | OPEN |
| D-10 | Which shared TRTT assets/repos may be evaluated? | OPEN — source-by-source review |
| D-11 | Exclude AI/automation from first release? | OPEN — recommended default: yes |
| D-12 | Initial brand/product name and public positioning | OPEN |

## 16. Evidence baseline and change control

Inspected 2026-12-12: public repository TRTT-VOYAGE/TRTT-CLIENTFLOW; default branch observed main; README says “TRTT CLIENTFLOW”; metadata reports a GitHub Pages homepage. This is not proof of a functioning product. No complete source audit, customer/competitor research, security audit, legal review, or deployment verification is claimed.

This blueprint remains in the Private Vault; do not copy it publicly without approval. Preserve source history. Reuse requires independent ownership/license/provenance/dependency/security review. Use focused feature branches and PRs; Owner reviews and merges. No Actions dispatch/rerun, paid service, external connection, billing, production data, deployment, or public release is authorised here. Keep protected Vault assets untouched. Distinguish proposed, approved, implemented, tested, merged, released, and live-verified states.

---

**Current status:** EXPANDED BLUEPRINT PROPOSAL — OWNER REVIEW REQUIRED  
**Implementation:** NOT VERIFIED · **Research:** NOT DONE · **Stack:** NOT SELECTED  
**Automated tests:** NOT TESTED · **Deployment:** NOT VERIFIED  
**Next gate:** Owner review of D-01–D-12, then read-only technical baseline and focused discovery.

**TRTT VOYAGE — Truth First. Evidence Before Claims.**
