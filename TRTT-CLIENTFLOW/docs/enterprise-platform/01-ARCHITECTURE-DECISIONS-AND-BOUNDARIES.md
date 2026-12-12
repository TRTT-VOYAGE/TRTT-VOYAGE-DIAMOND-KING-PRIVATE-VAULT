# Architecture Decisions and Product Boundaries

**Status:** Proposed architecture; Owner approval required.  
**Related:** T-0 Enterprise Platform Master Blueprint.  
**Implementation status:** NOT STARTED.

## Decision 1 — Product separation

CRM, ERP and Smart Invoice remain separately usable products with independent domain ownership, release evidence and product roadmaps. A shared platform foundation provides identity, workspace membership, authorization primitives, audit, localization, notifications and operational contracts. Shared foundation does not mean shared unrestricted database access.

## Decision 2 — Start with a modular monolith

The initial implementation should prefer a modular monolith with explicit module boundaries. This minimizes infrastructure and operational cost while the product and workload are unvalidated. Extract services only when measured scale, isolation, reliability or team ownership demonstrates a concrete need. Microservices are not a status symbol.

## Decision 3 — Stack is not selected

No framework, language, database, hosting provider, authentication vendor or cloud architecture is approved by this document. Select them through Architecture Decision Records after comparing:
- total cost at realistic low, medium and high usage;
- free/local development path and vendor lock-in;
- security maintenance and ecosystem maturity;
- Bangla/i18n and mobile accessibility;
- testability, migration support and hiring/maintenance capacity;
- data residency, backup/restore and operational burden.

Do not add a paid dependency or service without explicit Owner approval.

## Decision 4 — Domain ownership

| Domain | Owning product/module | Forbidden shortcut |
|---|---|---|
| Leads, opportunities, pipeline | CRM | ERP writes CRM tables directly |
| Stock, warehouse, stock movements | ERP | CRM becomes stock ledger |
| General ledger and reconciliation | ERP | Invoice UI claims to be accounting ledger |
| Invoice document lifecycle | Smart Invoice | CRM recalculates posted financial documents |
| Identity and workspace membership | Shared platform | Product-specific shadow identity stores |
| Audit events | Shared platform contract; domain emits events | Silent edits to critical records |

## Decision 5 — Integration through contracts

Products integrate through versioned API/event contracts, scoped service identities, idempotency keys and explicit authorization. No product may query another product's private tables. Contract changes require compatibility tests and a migration/deprecation plan.

## Decision 6 — Equal safety for all plans

Tenant isolation, secure authentication, correct calculations, export capability and basic account protection are baseline requirements. Pricing tiers may change capacity, advanced workflows and support, but not fundamental safety.

## Decision 7 — No speculative AI dependency

AI is an optional adapter behind a capability boundary. Core CRM/ERP workflows must remain usable without a paid AI provider or network access. Human approval is required for external messages, financial actions, deletion and commitments.

## Open ADRs

- ADR-001: language/framework/runtime.
- ADR-002: database and tenant isolation strategy.
- ADR-003: authentication and session management.
- ADR-004: deployment, data region, backup and recovery.
- ADR-005: API/event transport and versioning.
- ADR-006: search, file storage and notification delivery.

Each ADR must state context, options, decision, consequences, cost assumptions, security implications, rollback path and approval status.

## Acceptance checklist

- [ ] Owner approves product boundaries.
- [ ] Each ADR is independently reviewed.
- [ ] No stack is described as selected until an ADR is approved.
- [ ] CRM can be operated without ERP.
- [ ] ERP can be operated without CRM.
- [ ] Invoice lifecycle does not silently become the general ledger.
- [ ] Cross-product access uses documented contracts.
- [ ] Free/no-cost-first constraint is preserved.

**Truth status:** architecture proposal only; no implementation or runtime verification.