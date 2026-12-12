# API and Event Contract Standard

**Status:** Proposed contract conventions; no endpoints implemented.  
**Implementation:** NOT STARTED.

## Contract principles

- Product domains own their data; other products use APIs/events, never direct table access.
- Every API is authenticated and authorized server-side.
- Every request that reads or mutates tenant data is scoped to an authorized workspace.
- Contracts are versioned and documented; breaking changes require a migration and deprecation window.
- Errors are stable, machine-readable and do not leak secrets or record existence across tenants.
- Pagination, filtering, sorting and export limits are explicit.
- Mutating operations support idempotency where retries could duplicate an effect.

## Proposed request metadata

- Request/correlation ID.
- Authenticated actor and authorized workspace context.
- API version.
- Idempotency key for supported mutations.
- Locale/timezone only as presentation preferences; server-side authorization never trusts client-supplied identity claims.

## Proposed event envelope

```json
{
  "event_id": "stable-unique-id",
  "event_type": "crm.opportunity.stage_changed",
  "event_version": 1,
  "occurred_at": "RFC3339 timestamp",
  "workspace_id": "opaque-workspace-id",
  "actor_id": "opaque-actor-id",
  "aggregate_type": "opportunity",
  "aggregate_id": "opaque-record-id",
  "correlation_id": "request-or-workflow-id",
  "data": {}
}
```

This is an illustrative schema, not a live event or a selected transport format. Sensitive personal or financial fields should not be placed in event payloads unless strictly necessary and explicitly authorized.

## Reliability requirements

- At-least-once delivery must be assumed unless a transport proves otherwise.
- Consumers must be idempotent and tolerate duplicate/out-of-order events.
- Retry with bounded backoff; route exhausted messages to a reviewable dead-letter queue.
- Record event schema version and consumer compatibility.
- Provide replay controls with authorization and audit.
- Do not let a replay repeat external payments, emails or other irreversible effects.

## Error model

Use stable codes such as VALIDATION_ERROR, AUTHENTICATION_REQUIRED, PERMISSION_DENIED, NOT_FOUND, CONFLICT, RATE_LIMITED and INTERNAL_ERROR. Tenant-isolation behavior should avoid confirming another tenant's record existence.

## Contract testing

- Producer schema validation.
- Consumer compatibility tests.
- Authorization and workspace-scope tests.
- Duplicate delivery and retry tests.
- Out-of-order event tests.
- Version migration and deprecation tests.
- Sensitive-field minimization checks.

## Not approved

No API route, webhook, event broker, external integration or provider is authorized by this document. Transport and implementation decisions require an ADR and Owner approval.

**Truth status:** contract standard proposal only.