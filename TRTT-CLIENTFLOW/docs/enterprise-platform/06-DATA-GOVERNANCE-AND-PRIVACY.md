# Data Governance and Privacy Controls

**Status:** Policy proposal; legal review required.  
**Implementation:** NOT STARTED.

## Data classification

| Class | Examples | Default handling |
|---|---|---|
| Public | Published help pages, public product metadata | May be public after review |
| Internal | Non-sensitive configuration, operational docs | Authenticated access |
| Confidential | Customer records, leads, business documents | Tenant-scoped least privilege |
| Restricted | Credentials, tokens, payment secrets, highly sensitive records | Dedicated secret handling; never in source control or ordinary logs |

Classification is a starting point, not a substitute for a documented processing purpose.

## Data minimization

For every field, record:
- business purpose and product owner;
- whether it is required or optional;
- lawful basis/consent requirement where applicable;
- who can read, change, export and delete it;
- retention period and deletion behavior;
- whether it is sent to a processor or AI provider.

Do not collect sensitive personal data merely because a field can be added.

## Customer controls

Design for:
- access and correction requests;
- export in a documented, usable format;
- deletion and retention exceptions;
- account closure and workspace transfer;
- consent/preference history where applicable;
- clear privacy notices and subprocessors;
- auditability of privileged access.

## Retention and deletion

Retention schedules must be defined per data class and jurisdiction. Deletion should cover primary records, search indexes, attachments, caches and downstream processors where applicable, while documenting lawful retention exceptions. Backup expiry must be explained; restoring a backup must reapply deletion/tombstone records where required.

## AI and external processors

- No customer content is sent to an AI or external provider by default.
- Provider, purpose, data categories, retention, location and contract terms require review.
- Tenant permissions apply to retrieval and summaries.
- AI output is untrusted; validate before storing or acting.
- Human approval is mandatory for external communications, financial actions, deletion and binding commitments.
- Provide a way to disable AI features without breaking core product workflows.

## Jurisdiction and legal review

The product ambition includes Bangladesh and potentially EU users. Applicable privacy, consumer, tax, accounting, data-transfer and electronic-marketing obligations depend on actual customers, data, providers and deployment. Qualified counsel must review the applicable obligations before launch. This document makes no GDPR, Bangladesh-law or other compliance certification claim.

## Synthetic test data

All development, CI and documentation examples must use synthetic data. Never copy real customer records into a repository, issue, screenshot or fixture.

**Truth status:** governance proposal; no privacy impact assessment or legal opinion completed.