# TRTT Voyage Enterprise Platform — T-0 Master Blueprint

**Owner:** Abu Taher · TRTT-VOYAGE  
**Execution marker:** T-0  
**Status:** FOUNDATION BLUEPRINT · OWNER REVIEW REQUIRED · NOT IMPLEMENTED  
**Target:** One shared platform foundation with independently releasable CRM, ERP, invoicing and automation products  
**Long-range code ambition:** Up to 1,000,000 lines of verified, maintainable first-party Pure Code; this is a planning ceiling, not a delivery claim or a reason to inflate code.

> Truth boundary: this document records an architecture and verification plan only. It does not claim that one million lines, any number of commits, five passing repository gates, production readiness, market leadership, or a live service already exists.

## 1. Owner direction and product promise

Build an enterprise-grade business platform whose capabilities are accessible to freelancers, micro-businesses, SMEs and large organizations without different standards of safety or correctness.

**Product principle:** same quality bar for every customer; plans may differ in limits and support, never in data isolation, security fundamentals, correctness or dignity.

**Market ambition:** compete through unusually strong value and low transparent pricing. "Cheapest" must be proven against current competitor prices and sustainable operating costs; do not advertise an unverified market-leading claim.

**Bangladesh-first, globally ready:** Bangla and English, mobile-first workflows, BDT and configurable currencies, local date/time formats, low-bandwidth resilience, and internationalization designed into the platform. EU/GDPR and Bangladesh legal obligations require jurisdiction-specific professional review before compliance claims.

## 2. Product boundaries

Products remain separate, independently usable and independently releasable:

1. **TRTT-CLIENTFLOW / CRM** — customers, contacts, leads, opportunities, pipeline, follow-ups, activities, service history and customer success.
2. **TRTT-ERP** — organization operations, purchasing, inventory, orders, finance foundations, approvals and operational reporting.
3. **Smart Invoice** — quotes, invoices, receipts, tax configuration, document lifecycle and export.
4. **Shared Platform Foundation** — identity, workspace/tenant isolation, authorization, audit, notifications, API contracts, localization, observability and safe data lifecycle.
5. **AI & Automation** — optional, permission-filtered assistance and deterministic workflow automation; human approval for external messages, financial actions, deletion and commitments.

CRM and ERP must not share a tangled domain schema. Integration occurs through versioned, documented APIs/events and explicit permissions. A customer can adopt CRM without ERP and ERP without CRM.

## 3. Architecture principles

- Modular monolith first unless measured scale or team boundaries justify service extraction.
- One canonical identity and workspace foundation, with product-scoped permissions.
- Server-enforced tenant isolation on every read, write, search, export, background job and attachment access.
- PostgreSQL is the current ecosystem proposal; final database/runtime/framework choice requires a recorded ADR and cost/security review.
- Stable IDs, explicit schema migrations, idempotent jobs, transactional boundaries and backward-compatible API versioning.
- No shared customer database access between products outside approved domain APIs.
- No dependency added for hypothetical features.
- Free/no-cost-first; no paid API, hosting tier, subscription, trial conversion or recurring service without separate Owner approval.
- Source code must be original or individually rights-cleared. Public availability is not permission to copy.
- Preserve upstream notices, licenses, provenance and modifications. No bulk import of the 30 Godown candidates.
- AI features must disclose what data they use, avoid training/data sharing assumptions, support opt-out, and never bypass product permissions.

## 4. Shared platform capabilities

### 4.1 Identity and access
Users, workspaces, memberships, invitations, roles, product entitlements, sessions, recovery, MFA-ready design and auditable access changes. Authentication provider is NOT SELECTED.

### 4.2 Tenant isolation
Workspace-scoped records, server-side authorization middleware, query scoping, background-job context, object-storage authorization, export scoping and cross-tenant denial tests. Tenant isolation is a release blocker, not a premium feature.

### 4.3 Data lifecycle
Data minimization, purpose/retention metadata, export, correction, deletion, backup/restore, audit retention and safe migration. Never use real customer data in fixtures or tests.

### 4.4 Audit and observability
Append-only or tamper-evident audit events for sensitive operations; correlation IDs, structured logs, metrics, health checks and alerting. Never log passwords, tokens, secrets or unnecessary personal data.

### 4.5 Platform APIs and events
Versioned contracts, authentication scopes, rate limits, idempotency, retries, dead-letter handling and schema compatibility. No direct database coupling across products.

### 4.6 Localization and accessibility
Bangla/English message catalogs, timezone-aware dates, currency-safe decimal arithmetic, keyboard and screen-reader access, responsive layouts and low-bandwidth behavior.

## 5. Product capability map

| Domain | CRM | ERP | Invoice | Shared foundation |
|---|---|---|---|---|
| Customer/contact | Owns CRM relationship view | References business party through contract | Uses approved billing party reference | Identity mapping and access policy |
| Sales pipeline | Owns leads/opportunities | Consumes won orders only through contract | Consumes approved billable document data | API/event contracts |
| Inventory | No stock ledger ownership | Owns stock and movements | Reads approved item/price snapshot | Versioned product identifiers |
| Accounting | No general ledger ownership | Owns finance ledger and reconciliation | Creates invoice documents; does not claim statutory accounting | Audit, currency and permissions |
| Tasks/workflow | CRM follow-ups | ERP approvals and operations | Invoice lifecycle reminders | Notifications and workflow runtime |
| Reporting | CRM metrics | ERP operational/financial metrics | Invoice metrics | Permission-aware analytics primitives |

## 6. Five-repository verification gates

These are five independent evidence gates, not five repositories that magically certify one another. Each gate must consume a pinned commit SHA, run or inspect its own scoped checks, publish a machine-readable result, and fail closed when evidence is missing. No gate may silently modify another repository.

### Gate 1 — Private Vault: provenance and release dossier
- Verify source manifest, commit pins, license/NOTICE, attribution, ownership and approved reuse scope.
- Record threat model, architecture decisions, data classification and unresolved risks.
- Block proprietary or uncleared resources.
- Output: signed-off-by-owner release dossier; until then status is NOT APPROVED.

### Gate 2 — DR-DK-SOVEREIGN-AI-OS: architecture and governance
- Validate module registry, repository map, dependency direction, API/event contracts, version policy and release evidence schema.
- Reject circular dependencies, unapproved repository writes, secret exposure and paid-service assumptions.
- Output: architecture conformance report tied to exact source SHAs.

### Gate 3 — DR-DK-SAAS-NEW: CRM/ERP business-domain correctness
- Validate product separation, domain invariants, authorization, migrations, data export/deletion and integration contract compatibility.
- CRM and ERP each require independent domain tests; invoice arithmetic requires decimal/rounding/tax tests.
- Output: product-domain test and contract report tied to exact source SHAs.

### Gate 4 — TRTT-CLIENTFLOW: customer-facing acceptance
- Validate real user journeys, responsive/mobile behavior, accessibility, input validation, empty/loading/error states, and no fake buttons.
- Test workspace isolation and role boundaries with synthetic users and data.
- Output: user-journey, accessibility and security acceptance report tied to exact source SHAs.

### Gate 5 — Command Center: operational readiness and evidence
- Validate health/readiness endpoints, version inventory, audit visibility, alert definitions, backup/restore evidence, incident runbooks and release traceability.
- Monitoring must not expose customer content or secrets.
- Output: operations/readiness report tied to exact source SHAs.

### Cross-repository release rule
- All five gates must report PASS for the same release candidate and its declared dependency SHAs.
- FAIL means release blocked. NOT TESTED, missing, stale or mismatched evidence also means release blocked.
- A green PR check is not proof of production deployment. Production readiness requires separate operational evidence.
- The gates must be implemented as safe, bounded checks. No workflow dispatch, deployment, external integration or paid service is authorized by this blueprint.

## 7. Code and commit integrity

"Pure Code" means original, necessary, maintainable first-party application logic, tests and security implementation. Exclude generated output, vendor trees, lockfiles, copied upstream code, minified bundles, empty scaffolding, duplicated code and documentation counted as application LOC.

Code size is not a quality metric. The one-million-LOC ambition is not a quota. If the correct implementation needs less code, ship less code. Never create meaningless commits to satisfy a commit-count target.

Every commit must:
- represent one coherent, reviewable change;
- include or update relevant tests when behavior changes;
- identify its module and intent in the message;
- avoid secrets and real customer data;
- be traceable to an issue/decision/acceptance criterion;
- pass local/offline checks available without triggering paid services.

A single PR may serve as the top-level release envelope, but enormous unreviewable diffs should be split into reviewable PRs or staged mergeable components. GitHub PRs are repository-scoped; cross-repository gates require explicit pinned evidence, not one PR pretending to span five repositories.

## 8. Pricing and equal-treatment model

Target a transparent, sustainable low-price model:
- Free entry tier with clear, honest limits.
- Low-cost Starter for individuals and micro-businesses.
- Professional for growing teams.
- Business for multi-team operations.
- Enterprise for advanced governance/support and negotiated scale.

Never paywall tenant isolation, encryption in transit, basic export, account security or correct financial calculations. Differentiate plans using capacity, advanced workflows, support and administrative convenience—not weaker safety for lower-paying customers.

Before publishing prices, calculate hosting, storage, backup, email/notification, support, tax, payment processing, abuse and recovery costs. Validate competitor prices from current sources and test willingness-to-pay with real users. Do not promise "lowest in market" without evidence and a sustainable cost model.

## 9. Delivery sequence and exit criteria

### Phase 0 — T-0 foundation (this document)
- Establish product boundaries, shared platform principles, five-gate model, code integrity and cost rules.
- Exit: blueprint reviewed by Owner; open decisions listed; no implementation claim.

### Phase 1 — repository and source audit
- Inspect complete trees, histories, licenses, notices, workflows, dependency manifests, security policies and branch protections for all five repositories.
- Deep-review each Godown candidate individually; keep HOLD unless every resource-specific gate passes and Owner approves.
- Exit: reproducible source inventory, dependency/SBOM evidence, threat model and reuse decisions.

### Phase 2 — architecture decisions and platform skeleton
- Record ADRs for stack, auth, database, tenancy, API, tests, localization, hosting and backup.
- Build a thin vertical slice with synthetic data and automated tenant-isolation tests.
- Exit: working end-to-end slice, migrations, API contract, tests and no paid dependency without approval.

### Phase 3 — CRM product
- Deliver contacts, companies, leads, pipeline, tasks, activities, search, import/export and audit.
- Exit: acceptance, security, migration, accessibility and data lifecycle tests pass.

### Phase 4 — ERP and invoice products
- Build ERP modules in safe sequence: parties, purchasing/orders, inventory, finance foundation, approvals and reports.
- Harden Smart Invoice arithmetic and document lifecycle independently.
- Exit: domain invariants, reconciliation and audit tests pass; qualified review where accounting/tax law requires it.

### Phase 5 — automation, AI and integrations
- Add only validated customer workflows; human approval for consequential external actions.
- Exit: scoped permissions, auditability, rate limits, retries, cancellation and cost controls verified.

### Phase 6 — production readiness
- Complete security review, backup/restore drill, load/performance tests, incident runbook, privacy/legal review, support plan and cost model.
- Exit: five repository gates PASS on pinned release candidate; Owner explicitly approves release.

## 10. Owner decisions still open

| ID | Decision | Current status |
|---|---|---|
| D-01 | Initial customer segment and first validated workflow | OWNER DECISION REQUIRED |
| D-02 | Final application stack and ADR | NOT SELECTED |
| D-03 | Identity/auth provider and recovery model | NOT SELECTED |
| D-04 | Database, tenancy strategy and data region | NOT SELECTED |
| D-05 | Initial free-tier limits and sustainable price ceiling | NOT SELECTED |
| D-06 | First release language and localization scope | PROPOSED: Bangla + English |
| D-07 | Hosting, backup and operational ownership | NOT SELECTED |
| D-08 | AI data-processing and external-provider policy | NOT APPROVED |

## 11. Current verified baseline

- Five target repositories were successfully fetched through the connected GitHub account during T-0.
- The account has Admin/Push permission on the five repositories at the time checked.
- The Private Vault is private; OS-AI and DR-DK-SAAS-NEW are private; TRTT-CLIENTFLOW and Command Center are public.
- Private Vault PR #36 and PR #37 were observed open and unmerged at T-0. PR #37 metadata reported mergeable=true at the time checked.
- The Godown registry is blueprint-only: 30 candidates, 5 first-party, 25 forks; approved=0, transferred=0, security-reviewed=0, dependency-reviewed=0 in the fetched registry snapshot.
- DR-DK-SAAS-NEW ERP-CRM notes explicitly keep CRM and ERP as separate products.
- No product code was implemented, copied, transferred, deployed or published by this T-0 document.
- No GitHub Actions workflow was dispatched by this T-0 work.

## 12. T-0 status

| Check | Result |
|---|---|
| Five target repository access | PASS — metadata fetched |
| Product boundary documented | PASS — proposal only |
| Five independent verification gates specified | PASS — design only, not implemented |
| Godown source promotion | BLOCKED — all candidates remain HOLD pending individual gates and Owner approval |
| Technology stack | NOT SELECTED |
| Product implementation | NOT STARTED |
| One-million-LOC target | PLANNING AMBITION ONLY |
| Commit-count target | NOT A QUALITY GATE |
| Five-gate execution | NOT IMPLEMENTED / NOT TESTED |
| Production readiness | NOT TESTED |
| Owner approval | WAITING |

---

**TRTT VOYAGE — Truth First. Evidence Before Claims.**  
**OWNER: ABU TAHER · AI: PR PREPARER · OWNER MERGES**
