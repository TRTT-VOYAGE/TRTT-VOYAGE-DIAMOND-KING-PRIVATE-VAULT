# Domain Model and Business Invariants

**Status:** Conceptual model; final schema pending ADRs and source audit.  
**Implementation:** NOT STARTED.

## Shared identity domain

- Workspace: tenant boundary and configuration owner.
- User: human identity; not itself a tenant.
- Membership: user-to-workspace relationship with status and role grants.
- Role/Permission: explicit capability set; deny by default.
- Session: authenticated context with expiry, revocation and security metadata.
- AuditEvent: actor, workspace, action, target, timestamp, outcome and correlation ID, with sensitive values minimized.

## CRM domain

- Company: organization record managed by CRM.
- Contact: person record managed by CRM.
- Lead: unqualified or qualifying prospect.
- Opportunity: potential commercial outcome with owner, amount/currency, stage and expected close date.
- Pipeline/Stage: configurable workflow with guarded transitions.
- Activity: call, meeting, email note or other recorded interaction.
- Task: assigned follow-up with due date, status and completion evidence.
- SupportCase: customer service request and resolution history.

## ERP domain

- BusinessParty: customer/supplier identity used by ERP, linked to CRM through stable external reference only when authorized.
- Product/SKU: sellable or stock-managed item.
- Warehouse/Location: stock location.
- StockMovement: immutable movement event; corrections use reversal/adjustment, not silent mutation.
- PurchaseOrder/SalesOrder: controlled commercial document lifecycle.
- Account/JournalEntry/JournalLine: accounting foundation; posted journal entries must balance.
- Approval: actor, policy, decision, timestamp and reason for sensitive operations.

## Smart Invoice domain

- Document: invoice, quotation or receipt with explicit type and lifecycle state.
- DocumentLine: quantity, unit price, discount, tax treatment and currency snapshot.
- TaxRule: jurisdiction and effective-date scoped configuration, subject to professional review.
- PaymentRecord: recorded payment state; must not imply bank settlement without provider evidence.

## Invariants

1. Every tenant-owned record has a workspace scope and server-side authorization.
2. A user cannot infer or access another workspace's records by changing IDs, filters, URLs, exports or job parameters.
3. Currency is explicit; never add amounts of different currencies without a documented conversion event and rate source.
4. Financial calculations use decimal arithmetic and a documented rounding policy, not binary floating-point for money.
5. Posted financial/stock events are not silently overwritten; use reversals or adjustments with audit evidence.
6. State transitions are validated server-side and are idempotent where retried.
7. Timestamps are stored consistently and rendered in the user's configured timezone.
8. Deletion/retention rules preserve legally required records only where a reviewed legal basis exists.
9. Cross-product references do not grant implicit read permission.
10. Reports reconcile to source records and disclose whether values are actual, estimated or forecast.

## Schema review checklist

- [ ] Primary/foreign keys and uniqueness constraints.
- [ ] Workspace-scoped indexes and query plans.
- [ ] Referential integrity and deletion semantics.
- [ ] Migration up/down or forward-recovery strategy.
- [ ] Decimal precision, currency and rounding policy.
- [ ] Timezone and date-boundary behavior.
- [ ] Audit event coverage for critical mutations.
- [ ] Synthetic fixtures and invariant tests.
- [ ] Cross-tenant negative tests.

**Truth status:** conceptual model only; no database schema or migration has been implemented.