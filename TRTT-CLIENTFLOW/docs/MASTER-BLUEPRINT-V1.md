# TRTT-CLIENTFLOW — Master Blueprint v1

**Document type:** Product discovery and architecture blueprint  
**Status:** PROPOSAL — OWNER DECISIONS REQUIRED  
**Owner:** Abu Taher / TRTT-VOYAGE  
**Source repository:** https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW  
**Private planning location:** Diamond King Private Vault  
**Prepared:** 2026-12-12

> **Truth boundary:** The public source repository currently contains only a minimal README titled “TRTT CLIENTFLOW”. No confirmed product requirements, implemented features, data model, architecture, integrations, tests, or deployment contract were found in the inspected source. This document is a planning proposal, not proof of implementation or Owner approval.

---

## 1. Executive direction

TRTT-CLIENTFLOW is proposed as a client and service workflow product: a workspace to help a business manage the journey from first enquiry through qualification, communication, proposal, delivery, follow-up, and relationship history.

This is a **working product hypothesis derived from the name “CLIENTFLOW”**, not a confirmed product definition. The Owner must confirm whether this direction is correct before implementation.

The product should be designed around a simple promise:

**Keep every client, conversation, commitment, and next action organised in one clear workflow.**

Potential target customers, pending Owner confirmation:
- Freelancers and independent service providers
- Small agencies and service businesses
- Small teams that need a lightweight client pipeline

Do not market these audiences as confirmed until validated.

## 2. Problem hypothesis

Small service businesses can lose track of enquiries, follow-ups, agreed work, deadlines, and client communication when information is scattered across messages, spreadsheets, and disconnected tools.

Potential problems to validate:
1. No single view of each client and their history.
2. Follow-up actions are forgotten or delayed.
3. Enquiry and sales stages are unclear.
4. Proposals, tasks, and delivery status are disconnected.
5. Owners cannot quickly see what needs attention today.

These are discovery hypotheses, not researched market findings.

## 3. Product vision and principles

### Vision
A straightforward, affordable, mobile-friendly client workflow system that reduces administrative friction and helps small businesses serve clients reliably.

### Product principles
- Owner control and transparent data handling.
- Mobile-first, accessible and easy to learn.
- Useful free/no-cost foundations before paid dependencies.
- No hidden charges, dark patterns, or deceptive claims.
- Privacy by design and least-privilege access.
- Exportability and clear data ownership.
- Human approval for consequential external actions.
- Evidence before claims; no demo presented as production.

## 4. Proposed MVP boundary

The following is a candidate MVP, pending Owner approval and user validation.

### Candidate core capabilities
1. **Client directory:** create, view, update, archive clients; search and filter.
2. **Client profile:** contact details, organisation, notes, tags, status, and activity history.
3. **Pipeline:** configurable stages for enquiries and opportunities.
4. **Follow-up tasks:** owner, due date, priority, status, reminders only after notification design is approved.
5. **Interaction timeline:** manually recorded calls, meetings, messages, and notes.
6. **Dashboard:** counts and actionable lists such as overdue follow-ups and active opportunities.
7. **Basic settings:** workspace profile, team roles, pipeline stages, and preferences.
8. **Data export:** a documented export of workspace-owned records.

### Explicit MVP non-goals
- Full accounting, invoicing, payroll, or tax filing.
- Full ERP or inventory management.
- Bulk marketing campaigns or unsolicited messaging.
- AI sending messages or making commitments autonomously.
- Payment processing or subscription billing.
- Complex automation builder.
- Native mobile apps before responsive web validation.
- Third-party integrations before their value, cost, permissions, and privacy impact are approved.

These boundaries prevent scope expansion; the Owner may change them.

## 5. Primary user journeys

### Journey A — Add and organise a client
1. User signs in to an authorised workspace.
2. User creates a client record.
3. System validates required fields and detects likely duplicates.
4. User opens the client profile and records a note or next action.
5. Activity appears in the client's timeline.

### Journey B — Move an enquiry through a pipeline
1. User creates an enquiry/opportunity linked to a client.
2. User selects a pipeline stage and records source/value only if needed.
3. User updates the stage after a real interaction.
4. System records who changed the stage and when.
5. Dashboard reflects the updated pipeline.

### Journey C — Complete a follow-up
1. User creates a follow-up task linked to a client or opportunity.
2. User sets owner, due date, priority, and description.
3. User sees upcoming and overdue tasks.
4. User marks the task complete and records the outcome.
5. Client timeline shows the activity.

### Journey D — Review the business day
1. User opens the dashboard.
2. User sees due/overdue tasks and recent client activity.
3. User opens a record and takes the next human-approved action.

## 6. Roles and permissions — proposal

| Role | Candidate permissions |
|---|---|
| Workspace Owner | Workspace settings, members, all records, export and deletion approvals |
| Administrator | Manage records and members within Owner-granted scope |
| Member | Work with assigned/shared clients and tasks |
| Read-only | View explicitly permitted records |

Rules:
- Workspace isolation must be enforced server-side, not only in the UI.
- Users must not access another workspace by changing an identifier.
- Role changes and sensitive actions should be auditable.
- Exact roles and sharing model require Owner approval.

## 7. Candidate information architecture

- Dashboard
- Clients
  - Client list
  - Client profile
  - Activity timeline
- Pipeline
  - Opportunities / enquiries
  - Stage board and list
- Tasks
  - My tasks
  - Team tasks, if enabled
  - Due and overdue
- Reports (minimal MVP summaries only)
- Workspace settings
  - Profile
  - Members and roles
  - Pipeline configuration
  - Data export

Navigation labels and final information architecture require usability review.

## 8. Conceptual data model

This is a logical starting point, not a final schema.

| Entity | Purpose | Key relationships |
|---|---|---|
| Workspace | Tenant / business boundary | Owns members and business records |
| User | Authenticated person | Membership in one or more workspaces only if approved |
| Membership | User role within workspace | Workspace + user + role |
| Client | Person or organisation served | Belongs to workspace |
| Opportunity | Potential engagement / enquiry | Linked to client and pipeline stage |
| PipelineStage | Configurable workflow state | Belongs to workspace |
| Task | Follow-up or work action | Linked to workspace; optionally client/opportunity |
| Activity | Recorded interaction or change | Linked to client and actor |
| Attachment | Optional client document | Access controlled; storage policy required |
| AuditEvent | Security-sensitive change history | Actor, workspace, action, timestamp |

Data minimisation:
- Collect only fields required for the approved workflow.
- Avoid storing sensitive identity, health, payment-card, or unrelated personal data.
- Define retention, export, correction, and deletion policies before production.
- Never put real customer data in development fixtures or screenshots.

## 9. Architecture direction — undecided pending repository inspection

The source repository's README alone does not establish a framework or runtime. Do not select or install a stack by assumption.

Architecture qualities required:
- Clear separation between presentation, application logic, and persistence.
- Server-side authentication and authorisation.
- Strict tenant/workspace data isolation.
- Validated input and safe error handling.
- Database migrations and reproducible local setup.
- Automated unit and integration tests.
- Accessible responsive UI.
- Structured logs without secrets or unnecessary personal data.
- Export and recovery strategy.

### Stack decision gate
Before selecting technology, inspect the full repository tree, workflows, Pages configuration, commit history, license, and any existing code. Compare candidate stacks against:
- Current code and maintainability
- Free-tier limits and long-term operating cost
- Security and access-control maturity
- Mobile performance and accessibility
- Testability and deployment fit
- Data portability and lock-in

No paid service, hosting upgrade, API subscription, or billing commitment without separate Owner approval.

## 10. Security, privacy, and compliance workstream

Before real client data is accepted:
- Threat-model authentication, workspace isolation, invitations, exports, and attachments.
- Use least privilege and secure session handling.
- Protect secrets outside source control.
- Validate and encode untrusted input.
- Rate-limit sensitive endpoints where appropriate.
- Establish backup, restore, retention, and incident-response procedures.
- Define privacy notice, lawful basis, data subject request handling, and processor/vendor review appropriate to the markets served.
- Review GDPR obligations if serving people in the EU; obtain qualified legal advice for final compliance decisions.
- Do not claim GDPR compliance merely because a privacy page exists.

## 11. Integrations — deferred decision register

No integration is approved or configured by this blueprint.

Potential future candidates, only after need and cost review:
- Email/calendar for human-managed follow-up
- WhatsApp or Telegram links for user-initiated communication
- Import/export with CSV
- Accounting or invoicing tools
- Automation/webhook endpoints

For each integration, record purpose, data exchanged, scopes/permissions, vendor terms, cost, failure handling, and test evidence. Never store provider credentials in the repository.

## 12. UX, accessibility, and localisation

Candidate baseline:
- Responsive mobile-first layouts.
- Keyboard-operable navigation and forms.
- Visible focus states and meaningful labels.
- Sufficient contrast and readable typography.
- Clear empty, loading, success, and error states.
- Confirmation for destructive actions.
- Dates, time zones, currency, and phone numbers handled explicitly.
- English as a candidate initial language; Bangla and Italian are possible future localisation options, pending Owner confirmation.

## 13. Quality and acceptance gates

### Discovery gate
- [ ] Owner confirms product purpose and target customer.
- [ ] Owner approves the problem statement.
- [ ] At least one real user workflow is prioritised.
- [ ] MVP scope and non-goals are approved.
- [ ] Data sensitivity and retention needs are documented.
- [ ] Cost ceiling and hosting constraints are explicit.

### Architecture gate
- [ ] Full source repository inspected.
- [ ] Stack and deployment approach selected with evidence.
- [ ] Data model and tenant boundary reviewed.
- [ ] Authentication and role model approved.
- [ ] Threat model and privacy plan reviewed.
- [ ] License and dependency provenance checked.

### MVP acceptance candidates
- [ ] A user can create and find a client in their own workspace.
- [ ] A client profile shows its permitted activity history.
- [ ] An opportunity can move through approved pipeline stages.
- [ ] A user can create, assign, and complete a follow-up task.
- [ ] Dashboard lists the correct due and overdue tasks.
- [ ] Workspace isolation tests reject cross-tenant access.
- [ ] Role tests reject unauthorised actions.
- [ ] Export contains only authorised workspace records.
- [ ] Core flows work at mobile viewport sizes.
- [ ] Automated tests and manual acceptance results are recorded.

No acceptance item is PASS until it is implemented and tested against the agreed criteria.

## 14. Delivery roadmap — proposed sequence

| Phase | Deliverable | Exit condition |
|---|---|---|
| 0 — Discovery | Product brief, users, workflows, scope | Owner-approved brief |
| 1 — Repository audit | Code, workflows, license, stack, deployment inventory | Evidence-backed technical baseline |
| 2 — UX & architecture | Wireframes, data model, security boundaries, ADR | Owner-approved design |
| 3 — Foundation | App shell, auth, workspace isolation, migrations | Tests prove access boundaries |
| 4 — Client core | Client directory, profile, timeline | Client journey accepted |
| 5 — Workflow core | Pipeline and follow-up tasks | End-to-end workflow accepted |
| 6 — Dashboard & export | Actionable dashboard, data export | Accuracy and export tests pass |
| 7 — Release readiness | Security, accessibility, privacy, recovery, cost review | Owner release approval |

No calendar estimate is committed until repository complexity and scope are known.

## 15. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Product purpose remains ambiguous | Owner discovery gate before implementation |
| Scope expands into full ERP/CRM | Enforce MVP non-goals and change requests |
| Cross-workspace data exposure | Server-side tenant scoping and adversarial tests |
| Paid service surprises | Free-first evaluation; explicit cost approval |
| Excessive personal data | Data minimisation and retention policy |
| Premature integrations | Defer until value, permissions, and cost are approved |
| Documentation mistaken for implementation | Separate planned / implemented / tested / deployed states |

## 16. Decision register — Owner input required

| ID | Decision | Current status |
|---|---|---|
| D-01 | Is CLIENTFLOW a client-management / CRM workflow product? | OPEN |
| D-02 | Primary customer: freelancer, agency, service company, or another group? | OPEN |
| D-03 | Single-user first or multi-user workspace from MVP? | OPEN |
| D-04 | Which workflow is the first must-have: leads, clients, tasks, or projects? | OPEN |
| D-05 | Preferred language(s) for MVP? | OPEN |
| D-06 | Must MVP remain entirely free to operate? | OPEN — default planning assumption: no paid commitments |
| D-07 | Is this a standalone product or a module in the wider TRTT SaaS portfolio? | OPEN |
| D-08 | Is customer data expected in the first release? | OPEN |

## 17. Current repository facts and evidence boundary

Inspected on 2026-12-12:
- Public repository: https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW
- Default branch: `main`
- Visibility: public
- Repository root contains `README.md`.
- README content: `TRTT CLIENTFLOW` only.
- Repository metadata reports GitHub Pages homepage: https://trtt-voyage.github.io/TRTT-CLIENTFLOW/
- The Pages URL in metadata is not proof that a working product is deployed.
- No requirements, implementation, tests, integrations, or deployment behavior are claimed by this document.

## 18. Change control and governance

- This blueprint is stored only in the private Vault.
- Do not copy private Vault documents into the public source repository.
- Preserve the original source repository and its history.
- Use scoped feature branches and pull requests.
- Owner reviews and merges; the assistant does not merge.
- No Actions dispatch, paid service, external integration, production data, deployment, or publication is authorised by this planning document.
- Protected Vault assets remain untouched.
- Update this blueprint additively when the Owner approves decisions; keep decision history traceable.

---

**Current status:** BLUEPRINT PROPOSAL — NOT OWNER-APPROVED  
**Implementation:** NOT STARTED / NOT VERIFIED  
**Tests:** NOT TESTED  
**Deployment:** NOT VERIFIED  
**Next gate:** Owner confirms the product direction and decisions D-01 through D-08.

**TRTT VOYAGE — Truth First. Evidence Before Claims.**
