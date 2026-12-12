# TRTT-CLIENTFLOW — Architecture & Resource Map v1

**Document type:** Architecture discovery / resource triage  
**Status:** INITIAL MAP — OWNER DECISIONS REQUIRED  
**Owner:** Abu Taher / TRTT-VOYAGE  
**Prepared:** 2026-12-12  
**Private planning location:** Diamond King Private Vault  
**Source product repository:** https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW

> **Truth boundary:** The source repository's inspected README contains only the title TRTT CLIENTFLOW. This map is a proposal based on the private Master Blueprint, TheRules and the two public upstream repositories previously supplied for evaluation. It is not evidence that any upstream code has been imported, that a stack has been selected, or that product requirements have been approved.

---

## 1. Decisions carried forward from governing sources

This map follows these source constraints:

- TheRules is the public constitution; read its current README and applicable archive before project work.
- Preserve original ideas, attribution, provenance and history. Prefer additive organization over deletion.
- Audit source, license, dependencies and security before reuse. A public fork or repository is not automatically safe or commercially reusable.
- Free/no-cost first. No paid service, API, subscription or hosting commitment without separate Owner approval.
- Candidate SaaS default for new work: TypeScript + Node.js + PostgreSQL. Existing repositories retain their current stack unless the Owner approves a migration.
- Supabase may be evaluated for database/auth/storage only after security and data-boundary review.
- AI prepares scoped PRs; Abu Taher reviews and merges. No direct main writes, self-merge, deployment, publication or Actions dispatch.
- Missing evidence is NOT VERIFIED, not PASS.

Sources:
- TheRules README: https://github.com/TRTT-VOYAGE/TheRules
- Preserved Archive: https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/archive/README-PRE-PORTAL-2026-12-10.md
- Private 13-repository Master Blueprint: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/docs/TRTT-VOYAGE-13-REPOSITORY-MASTER-BLUEPRINT-V1.md
- CLIENTFLOW Master Blueprint: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/TRTT-CLIENTFLOW/docs/MASTER-BLUEPRINT-V1.md

## 2. Product boundary

The current working hypothesis is a mobile-first client workflow product for small service businesses:

**Enquiry → Client → Opportunity → Follow-up → Delivery handoff → Relationship history**

This remains a hypothesis until Owner approval and user validation. The first release should stay narrow: client records, a simple pipeline, follow-up tasks, an activity timeline, a compact dashboard and workspace data export.

Out of scope for the first MVP unless separately approved: accounting, payroll, tax filing, full ERP/inventory, bulk marketing, autonomous messaging, payments/billing, complex workflow automation and native mobile apps.

## 3. Resource triage — inspected evidence only

| Resource | Observed evidence | Potential role | Decision now | Reuse gate |
|---|---|---|---|---|
| Turf.js — https://github.com/Turfjs/turf | Previously reviewed in this project; classified as useful geospatial reference, not a required CLIENTFLOW dependency | Optional future territory/radius/route analytics if a validated customer workflow requires it | **KEEP AS REFERENCE; DO NOT FORK OR IMPORT NOW** | Reassess only against a concrete geospatial requirement; verify current license, package health, selected modules and bundle/runtime cost |
| DenisCarriere/geocoder — https://github.com/DenisCarriere/geocoder | GitHub metadata: public, Python, MIT, default branch master, 1,654 stars, 292 forks, 125 open issues; last push reported 2024-04-20 | Reference for address/geocoding concepts or a separate Python-side research tool | **REFERENCE ONLY; NOT AN MVP DEPENDENCY** | Inspect README, code, tests, provider adapters, API terms, rate limits, privacy and current maintenance before any adoption. MIT metadata alone does not clear provider terms or operational suitability |
| TRTT-CLIENTFLOW source repository | Public repository; inspected root README is only TRTT CLIENTFLOW; GitHub Pages metadata in the prior blueprint is not proof of a working deployment | Canonical product source | **PRESERVE; IMPLEMENTATION NOT VERIFIED** | Full tree, workflows, history, license, branch protections and deployment audit before stack selection or code changes |
| TRTT-CLIENTFLOW private blueprint | Candidate MVP and data model documented; D-01 through D-08 remain open | Product discovery baseline | **PROPOSAL; OWNER APPROVAL REQUIRED** | Owner confirms product direction, users, workflow, language, cost ceiling and data expectations |
| TheRules + preserved Archive | Defines factory catalog, repository passport, provenance, design, engineering, GitOps, quality/security, SOP, integration and evidence systems | Governance and engineering standards | **GOVERNING REFERENCE** | Apply the relevant current source before each implementation task |

**Important:** The 30-candidate Godown registry has not yet been individually inspected in this work unit. No candidate from that registry is approved, rejected or transferred by implication. A separate evidence-backed candidate-by-candidate review is required before selecting additional resources.

## 4. Proposed architecture — logical layers, not selected implementation

```mermaid
flowchart TD
  U[Owner / Team User] --> UI[Responsive Client Workspace]
  UI --> API[Application API]
  API --> AUTH[Authentication and Workspace Authorization]
  API --> CORE[Client Workflow Domain]
  CORE --> DB[(PostgreSQL Data Store)]
  CORE --> AUDIT[Audit Event Service]
  CORE --> TASKS[Follow-up Task Service]
  CORE --> EXPORT[Workspace Export]
  EXT[Optional External Adapters] -. gated .-> API
  GEO[Optional Geospatial Capability] -. only if approved need .-> CORE
  AUDIT --> DB
```

The diagram is a logical proposal. It does not assert that these components exist or that any external adapter is configured.

### Layer responsibilities

1. **Presentation:** accessible, responsive dashboard, client list/profile, pipeline and task views.
2. **Application/API:** validation, business rules, pagination, safe errors and explicit authorization checks.
3. **Identity and tenancy:** authenticated users, workspace membership and server-enforced workspace isolation.
4. **Domain services:** clients, opportunities, pipeline stages, tasks and interaction history.
5. **Persistence:** relational schema, migrations, constraints and backup/export design.
6. **Audit/evidence:** actor, workspace, event, timestamp and before/after metadata where appropriate; never log secrets.
7. **Adapters:** optional email/calendar/geocoding or messaging links, each separately approved for data scope, vendor terms, cost and failure handling.

## 5. Initial data boundary

Candidate entities from the Master Blueprint:

- Workspace
- User
- Membership
- Client
- Opportunity
- PipelineStage
- Task
- Activity
- Attachment (defer until storage and access rules are designed)
- AuditEvent

Every business record must carry a workspace boundary and be queried through server-side authorization. Client-side filtering alone is not security. Cross-workspace access tests are mandatory before real customer data.

Data minimisation is required: do not collect sensitive identity, health, payment-card or unrelated personal data. Define retention, export, correction and deletion behavior before production.

## 6. Dependency policy

### Required for the proposed MVP
- A maintainable application runtime and framework — **not selected**.
- A relational database — PostgreSQL is the ecosystem default proposal, **not yet selected for this repository**.
- Server-side authentication and authorization — implementation choice **not selected**.
- Automated unit/integration tests — exact runner **not selected**.

### Deferred / optional
- Supabase: evaluate only after tenant isolation, auth model, data location, backup/restore, free-tier limits and exit strategy are documented.
- Geocoding: defer until a customer journey requires normalized addresses or map-based workflow. Prefer user-entered address data first.
- Turf.js: defer until a specific spatial calculation is approved. Do not add a large dependency for hypothetical features.
- Email/calendar, WhatsApp/Telegram, accounting and webhook integrations: no integration is approved by this map.

### Cost guardrails
- No paid APIs, paid tiers, trial conversions or recurring services without explicit Owner approval.
- Record estimated usage limits, data egress, storage, backups and lock-in before selecting a vendor.
- A free tier is not assumed to be unlimited or suitable for production.

## 7. Security, privacy and quality gates

Before real client data is accepted:

- Threat-model authentication, workspace isolation, invitations, exports and attachments.
- Enforce authorization server-side on every record access and mutation.
- Validate and normalize all untrusted input; protect against injection and unsafe file uploads.
- Rate-limit sensitive endpoints where appropriate.
- Keep secrets out of Git, logs, screenshots, issues and documentation.
- Define data retention, correction, export, deletion and incident response.
- Review GDPR obligations for EU users; this document is not a legal compliance determination.
- Test workspace isolation and role boundaries with adversarial cases.
- Verify keyboard access, labels, contrast, responsive behavior and reduced motion.
- Use synthetic fixtures only; never commit real customer records.

## 8. Proposed folder map — pending repository audit

Do not create these folders in the public source repository until its full tree and existing conventions are inspected.

```text
src/
  app/                 # routes and application shell
  modules/
    clients/           # client records and profiles
    pipeline/          # opportunities and stages
    tasks/             # follow-up work
    activities/        # interaction timeline
    dashboard/         # actionable summaries
  server/
    auth/              # identity and access policy
    tenancy/           # workspace isolation
    persistence/       # database and migrations
    audit/             # auditable events
    export/            # workspace data export
  shared/              # validation, errors and shared types
tests/
  unit/
  integration/
  security/
docs/
  architecture/
  decisions/
  security/
```

This is a candidate information architecture, not a claim about the existing repository tree.

## 9. Next review sequence

1. Inspect the complete CLIENTFLOW repository tree, workflows, history, license, branch and deployment metadata.
2. Inspect the Godown registry and each relevant candidate's source, license, notices, dependencies and security posture.
3. Compare only relevant candidates against the narrow MVP; record KEEP / REFERENCE / HOLD / REJECT with evidence.
4. Confirm Owner decisions D-01 through D-08 in the Master Blueprint.
5. Produce a stack decision record and a tenant-isolation threat model.
6. Only after approval, prepare a separate implementation PR in the public CLIENTFLOW repository.

No product implementation, external integration, production data, deployment or publishing is authorized by this planning document.

## 10. Status

| Work item | Status |
|---|---|
| TheRules README reviewed | PASS — fetched from current default branch |
| Preserved Archive reviewed | PASS — fetched from current default branch |
| CLIENTFLOW Master Blueprint reviewed | PASS — fetched from private Vault |
| CLIENTFLOW source README checked | PASS — title-only content confirmed |
| Turf.js disposition | REFERENCE ONLY — no import/fork |
| DenisCarriere/geocoder metadata | PARTIAL REVIEW — README/code/provider terms not yet inspected |
| 30 Godown candidates | NOT REVIEWED |
| Product direction / D-01…D-08 | WAITING FOR OWNER |
| Stack selection | NOT SELECTED |
| Implementation / tests / deployment | NOT STARTED / NOT TESTED / NOT VERIFIED |

---

**TRTT VOYAGE — Truth First. Evidence Before Claims.**  
**OWNER: ABU TAHER · AI: PR PREPARER · OWNER MERGES**
