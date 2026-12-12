# Product Scope and Acceptance Criteria

**Status:** Proposed scope; customer validation pending.  
**Implementation:** NOT STARTED.

## Customer promise

A small business owner should be able to understand the next action for each customer, opportunity, delivery commitment and support issue without needing enterprise IT staff. Large organizations should gain governance and scale without a separate lower-quality product.

The first customer segment is not yet selected. Freelancers, service businesses, agencies, consultants and SMEs are hypotheses—not validated market findings.

## CRM release slices

### CRM-0 — Secure workspace foundation
- Workspace, user, membership and role concepts.
- Server-side authorization on every record operation.
- Synthetic seed data only.
- Audit events for membership and permission changes.
- Acceptance: unauthorized and cross-workspace requests are denied in automated tests.

### CRM-1 — Customer records
- Contacts and companies.
- Search, filters, duplicate review and validation.
- Activity timeline and notes with access controls.
- Export, correction and deletion workflows.
- Acceptance: CRUD, deduplication, export and deletion tests pass; tenant scope is verified.

### CRM-2 — Sales workflow
- Lead capture, source, owner and qualification.
- Configurable pipeline and controlled stage transitions.
- Opportunities, follow-up tasks and reminders.
- Win/loss outcomes with reason taxonomy.
- Acceptance: state transitions, permissions, audit and date/time edge cases pass.

### CRM-3 — Service and retention
- Support cases, assignment, status and customer history.
- Service-level targets only when definitions and operational coverage exist.
- Renewal and retention indicators must be explainable.
- Acceptance: no unsupported SLA or predictive claims; all report metrics drill down to permitted records.

## ERP release slices

ERP remains a separate product. Its initial phases are organization foundation, parties, purchasing/orders, inventory movements, finance foundations, approvals and reports. Accounting correctness, inventory valuation and jurisdiction-specific tax require specialist review before production claims.

## Smart Invoice release slice

Invoice/quotation/receipt modes, decimal-safe line arithmetic, configurable tax, discounts, rounding policy, currency display, document numbering, print/PDF and data export. Invoice documents are not automatically a statutory accounting system.

## Non-functional acceptance

- Mobile-first responsive behavior, including narrow Android screens.
- Bangla and English localization with no hard-coded UI strings in business logic.
- Accessible keyboard navigation, focus, labels and screen-reader names.
- Low-bandwidth behavior and clear save/error state.
- Safe handling of invalid input and untrusted imported data.
- No fake buttons, fake integrations or sample values presented as real.
- Every KPI has a definition, period, source and drill-down permission check.

## Release gate

A feature is accepted only when its user story, permissions, data lifecycle, tests, error states, accessibility and documentation are reviewed. A screenshot or a successful build alone is insufficient.

**Truth status:** requirements proposal; no customer research or product tests have been completed by this document.