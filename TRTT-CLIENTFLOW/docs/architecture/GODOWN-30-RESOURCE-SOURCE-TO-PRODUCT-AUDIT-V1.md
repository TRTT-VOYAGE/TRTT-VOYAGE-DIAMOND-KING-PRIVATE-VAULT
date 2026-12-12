# TRTT-CLIENTFLOW — Godown 30-Resource Source-to-Product Audit v1

**Owner:** Abu Taher  
**Prepared:** 2026-12-12  
**Status:** BATCH 1 TRIAGE COMPLETE · BATCH 2/3 DEEP REVIEW PENDING  
**Destination:** Private Vault / TRTT-CLIENTFLOW  
**Source inventory:** `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` — `governance/registry/godown-30-resource-promotion-plan.json`  
**Godown snapshot recorded by registry:** `2fbab54d1c32673c68c2014b641aac180011d508`

> **Truth boundary:** This is a source-to-product fit and first-batch evidence report, not a legal opinion, complete source-code audit, SBOM, vulnerability scan, or authorization to copy/transfer code. The canonical registry says 30 candidates, 5 first-party, 25 forks, 0 approved, 0 transferred, 0 security-reviewed and 0 dependency-reviewed. Those historical values are preserved as the baseline, not upgraded by this report.

---

## 1. Executive decision

**Best direct CLIENTFLOW source candidate: #05 — `TRTT-VOYAGE/DR-DK-SAAS-NEW`.**

Its existing `saas_mvp/trtt_crm.html` is a first-party, browser-local CRM MVP with contacts, leads, pipeline stages, follow-up tasks, search, JSON import/export, CSV contact export and a bounded browser-local audit list. It uses DOM text nodes / `textContent` rather than `.innerHTML` in the inspected source. The repository test checks required feature markers, absence of `.innerHTML`, and JavaScript syntax with Node. The two GitHub Actions checks associated with merged PR #23 are recorded as completed/success.

**But it is not a hosted SaaS foundation yet.** The page itself discloses localStorage-only operation and no login, cloud sync, multi-user access, email/SMS integration or production backup. No server-side tenant isolation, hosted persistence, browser-level interaction test, or production readiness is established by this inspection.

**Recommendation:** use #05 as the first-party behavioral and requirements reference for CLIENTFLOW. Do not copy it or merge the products automatically. After Owner approval, implement a separately scoped CLIENTFLOW version with server-enforced workspace isolation, authentication, durable persistence, migration tests and explicit export/deletion behavior.

No Batch 1 external fork is recommended as a CLIENTFLOW runtime dependency.

## 2. Canonical inventory baseline

The canonical 30-resource plan is at:
https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/blob/main/governance/registry/godown-30-resource-promotion-plan.json

Its policy requires a pinned source SHA, full licence/NOTICE and provenance review, dependency/supply-chain review, security/privacy review, duplicate/destination review and explicit per-resource Owner approval. It disables code copying and automatic transfer by default. Source repositories must remain unchanged.

The prior audit is explicitly limited to metadata, root-license and repository-tree review. It is not full legal, source, dependency or security certification.

## 3. Batch 1 — source evidence and CLIENTFLOW fit (01–10)

### 01 — DR-DK-SOVEREIGN-AI-OS
- Class: first-party; route: self-reference / no transfer; decision remains HOLD.
- Product fit: governance, evidence, repository routing and review-policy reference only. It is the orchestration/control plane, not a CRM domain module.
- Disposition: **REFERENCE ONLY — NO CODE TRANSFER**. Reconcile contracts/registry only where needed; never copy OS-AI into CLIENTFLOW.
- Deep source/dependency/security audit: not required for self-reference in this product decision; OS-AI governance remains its own system.

### 02 — TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-
- Class: first-party; proposed route: integration contract.
- Current `main` SHA observed: `891ebd79a6fc2ad95751eda746a0766570792e86`.
- Root README and root LICENSE inspected. LICENSE is an Owner-scoped MIT grant limited to original first-party work; it does not automatically grant rights to embedded third-party assets.
- Root tree includes navigation, automation, data, docs, integrations, memory, scripts, tests and prototypes.
- Product fit: owner/operator console and status/control interface, not the CLIENTFLOW customer-record engine.
- Disposition: **LATER CONTRACT ONLY**. No shared database, credentials, direct writes or control-plane dependency in CLIENTFLOW MVP.
- Remaining: full third-party notices/assets and API/auth boundary review.

### 03 — TRTT-VOYAGE-DIAMOND-KING-PRIVATE-VAULT
- Registry repository ID: `1471738231`; registry display name contains a stale hyphen variation. Current actual repository name is `TRTT-VOYAGE-DIAMOND-KING-PRIVATE-VAULT`.
- Class: first-party private material; rights gate: BLOCKED_PROPRIETARY.
- Product fit: none for runtime. It is a private planning and memory workspace.
- Disposition: **BLOCKED — REFERENCE METADATA ONLY**. Do not copy private source, notes, personal data or assets into CLIENTFLOW. No content-level audit was attempted.

### 04 — TRTT-Voyage-Publishing-Website
- Class: first-party; proposed route: integration contract.
- Current `main` SHA observed: `78a9ccb67f5b71dd28730ed18b6fe48d94b28681`.
- Root README and root LICENSE inspected. LICENSE is scoped to original first-party software; brand, editorial copy, images, themes and third-party assets are not automatically included.
- Root tree contains publishing/editorial, Blogger, API, automation and other independent product areas.
- Product fit: optional future case-study/content export or editorial integration; not a CRM core dependency.
- Disposition: **DEFER — CONTRACT ONLY AFTER CLIENTFLOW MVP**. No direct publishing from CLIENTFLOW and no private customer data in editorial workflows.

### 05 — DR-DK-SAAS-NEW
- Class: first-party; proposed route: integration contract; strongest direct source candidate.
- Current `main` SHA observed: `3b9f31b5098bb43fccab014d59c301cedc8d328e`.
- Root README and root LICENSE inspected. LICENSE is scoped to original first-party work; third-party dependencies/assets require separate review.
- `ERP-CRM.md` inspected. It directs ERP and CRM to remain separate products and records the existing CRM MVP as a separate application.
- `saas_mvp/trtt_crm.html` read from `main`; blob SHA: `7755e0c2ff815a241340a420c96d781f739b0d17`.
- Source features observed: contacts, leads, pipeline, follow-up tasks, search, local audit events, JSON export/import and CSV contacts export.
- Source disclosure: browser localStorage only; no login, cloud sync, multi-user access, email/SMS integration or production backup; warns against sensitive customer data.
- Rendering evidence: source uses `document.createElement`, `textContent`, `replaceChildren`; inspected source has no `.innerHTML`.
- Test file `tests/test_erp_crm_mvp.py` inspected; it checks feature markers, absence of `.innerHTML` and inline JavaScript syntax via `node --check`. It is not a browser end-to-end or tenant-isolation test.
- PR #23 is now confirmed **MERGED** (the older ERP-CRM.md status text saying OPEN is stale). Two associated Actions runs are completed/success: Repository Documentation and Python Test Validation; ERP and CRM MVP validation.
- Product fit: **HIGH — reuse as behavior/specification reference**, not as a ready-made hosted SaaS.
- Disposition: **RECOMMEND FOR OWNER-APPROVED CLIENTFLOW ADAPTATION PLAN**. No code copied in this audit.
- Mandatory gap before real customer data: server auth, workspace/tenant isolation, hosted persistence, access control, backups, audit durability, import validation, export/deletion tests, privacy/retention policy and browser-level testing.

Evidence:
- [ERP-CRM product notes](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW/blob/main/ERP-CRM.md)
- [CRM MVP source](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW/blob/main/saas_mvp/trtt_crm.html)
- [CRM/ERP validation test](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW/blob/main/tests/test_erp_crm_mvp.py)
- [Merged PR #23](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW/pull/23)

### 06 — Premium-blogger-templates
- Fork of `hazrat274/Premium-blogger-templates`; current `main` SHA: `164ab4549f632f456878179b71099f2f2d489ca7`.
- Root README is a short description only. Root listing contains many large Blogger XML templates, including names identifying premium themes and SFILE.MOBI copies.
- Root `LICENSE`, `LICENSE.md` and `NOTICE` were not found in inspected paths.
- Product fit: none for CLIENTFLOW.
- Disposition: **BLOCKED — DO NOT COPY, REDISTRIBUTE OR USE AS COMMERCIAL THEME MATERIAL** until upstream rights and per-template/per-asset provenance are proven. Filename or public availability is not a licence.

### 07 — firecrawl
- Fork of `firecrawl/firecrawl`; current `main` SHA: `cb8e1c09106eaa600dafad67806fbde5e0a708a8`.
- Root README and AGPL-3.0 LICENSE file fetched; the license header confirms AGPL-3.0. Docker Compose file inspected. Full legal-obligation analysis is not performed here.
- Docker Compose declares Redis, Postgres/NUQ and a Playwright microservice; this is a multi-service crawler stack, not a small embedded library.
- Registry reports 41 commits behind at its 2026-12-05 snapshot; that lag figure is historical and was not recomputed in this review.
- Product fit: at most a separate, optional research/website-ingestion service; not needed for contact, lead or follow-up workflows.
- Disposition: **HOLD — SPECIALIST AGPL / NETWORK-SERVICE REVIEW**. Do not embed source or deploy as a CLIENTFLOW dependency without a documented legal/architecture clearance. If a later customer requirement justifies crawling, evaluate a separately isolated service and data/robots/privacy controls.

### 08 — last30days-skill
- Fork of `mvanhorn/last30days-skill`; current `main` SHA: `4b82dc4d3143a5af5918fb2ac4f13f36265326aa`.
- Root README and MIT LICENSE inspected. `pyproject.toml` declares version 4.7.0, Python >=3.12 and no declared Python dependencies; `uv.lock` is present.
- Registry reports 68 commits behind at its 2026-12-05 snapshot; not recomputed here.
- Product fit: research/market-intelligence workflow, not CRM record management.
- Disposition: **REFERENCE ONLY / OPTIONAL FUTURE RESEARCH ADAPTER**. Keep research queries separate from customer records; no automatic ingestion into CRM and no customer PII in prompts.
- Remaining: inspect skill instructions, external tools/network behavior, prompt-injection boundaries and complete lockfile provenance before any adapter.

### 09 — agent-browser
- Fork of `vercel-labs/agent-browser`; current `main` SHA: `3f43a2affd9944298104b7bb39d5f241aef85e91`.
- Root README, Apache-2.0 LICENSE and package.json inspected. Package version 0.45.0; Node >=22; native Rust CLI/workspace, platform-specific optional packages, postinstall script and multi-platform build/release commands. pnpm lockfile is present.
- Registry reports 28 commits behind at its 2026-12-05 snapshot; not recomputed here.
- Product fit: optional isolated browser worker for a future, explicitly approved workflow; not a CLIENTFLOW MVP dependency.
- Disposition: **HOLD — SANDBOXED WORKER ONLY IF A CONCRETE USE CASE EXISTS**. Require domain allowlists, isolated sessions, no shared privileged cookies, no unrestricted file/network access, action confirmation and audit logs.
- Remaining: full lockfile/SBOM, postinstall/native build review, browser threat model and current upstream delta.

### 10 — n8n
- Fork of `n8n-io/n8n`; current `master` SHA: `fb1aec9c267dcf5684ef1820c65635141666a4ca`.
- Root README and package.json inspected; `LICENSE.md` and `LICENSE_EE.md` text fetched. The Sustainable Use terms limit use to internal business or non-commercial/personal purposes; the Enterprise License states production use requires a valid Enterprise license. Full legal advice is outside this audit.
- Root license is not a simple OSI MIT grant; repository includes Sustainable Use / Enterprise licensing boundaries. Package version 2.50.0; Node >=24; large monorepo with a 1.78 MB pnpm lockfile.
- Registry reports 704 commits behind at its 2026-12-05 snapshot; not recomputed here.
- Product fit: workflow orchestration reference only; CLIENTFLOW should own its own small, auditable workflow engine before considering an external orchestrator.
- Disposition: **BLOCKED FOR COMMERCIAL EMBEDDING / VENDING WITHOUT A VALID ENTERPRISE LICENSE AND SPECIALIST REVIEW**. The inspected Sustainable Use text limits usage to internal business or non-commercial/personal use; production use of Enterprise-covered software requires a valid Enterprise license. Do not vendor or make it a required runtime dependency.

## 4. Batch 1 result

| Candidate | CLIENTFLOW fit | Current disposition | Deep review state |
|---|---|---|---|
| 01 OS-AI | Governance only | Reference / no transfer | Self-reference; no product payload |
| 02 Command Center | Operator UI contract later | Defer | README + scoped LICENSE; third-party audit pending |
| 03 Private Vault | None | Blocked proprietary | No content copied or inspected |
| 04 Publishing Website | Optional editorial contract later | Defer | README + scoped LICENSE; content/assets review pending |
| 05 DR-DK-SAAS-NEW | High; existing CRM behavior | Adaptation candidate, approval needed | CRM source/test read; CI evidence verified; hosted security not tested |
| 06 Premium Blogger templates | None | Blocked missing licence | Root tree + README + missing license checks |
| 07 Firecrawl | Optional isolated crawler only | Hold / AGPL specialist review | LICENSE + Compose topology inspected; dependencies/security not tested |
| 08 last30days-skill | Low; research only | Reference / optional | MIT + pyproject; lockfile/security not audited |
| 09 agent-browser | Low; optional isolated worker | Hold | Apache + package metadata; lockfile/native/security not audited |
| 10 n8n | Low; orchestration reference | Blocked pending terms review | License files + package metadata; full terms review not legal advice |

**Batch 1 source-to-product classification: 10/10 classified.**  
**Full legal clearance: 0/10. Security review: 0/10. Dependency/SBOM review: 0/10. Code transfer: 0/10.**

## 5. All 30 — CLIENTFLOW product-fit routing

The following entries retain the canonical registry's prior route/rights decision and add a CLIENTFLOW fit assessment. Batch 2 and 3 entries are **catalog-level triage only**, not deep source audits.

| # | Candidate | CLIENTFLOW fit | Current route / stop condition |
|---:|---|---|---|
| 01 | DR-DK-SOVEREIGN-AI-OS | Governance only | Self-reference; no transfer |
| 02 | Command Center | Operator contract later | First-party; contract only |
| 03 | Private Vault | None | Proprietary; block source/data reuse |
| 04 | Publishing Website | Editorial contract later | Separate product; defer |
| 05 | DR-DK-SAAS-NEW | **High — CRM behavior reference** | Owner-approved adaptation plan only |
| 06 | Premium-blogger-templates | None | Missing licence; blocked |
| 07 | firecrawl | Low; optional crawler | AGPL specialist review; separate service only |
| 08 | last30days-skill | Low; research only | Optional adapter after prompt/tool review |
| 09 | agent-browser | Low; browser worker | Isolated sandbox only |
| 10 | n8n | Low; orchestration | Commercial/Sustainable Use terms blocked pending review |
| 11 | openclaw | Not CRM core | 4,084 commits behind in prior snapshot; stale runtime, rebase and sandbox review |
| 12 | superpowers | Engineering process only | Reference patterns; not product runtime |
| 13 | plugins | None until rights clear | Missing root licence; blocked |
| 14 | diagram-design | Documentation/design only | Optional reference; not runtime |
| 15 | stitch-skills | Design workflow only | Duplicate module; do not duplicate import |
| 16 | opensre | Operations only | Optional future SRE reference; dependencies/deployment review pending |
| 17 | nginx | Hosting edge only | Config reference; not app dependency |
| 18 | security-audit-skill | Security process only | Duplicate module; no duplicate import |
| 19 | CLI-Anything | Not CRM core | Shell/command execution sandbox required |
| 20 | openvino | None for MVP | Heavy isolated inference only if future need |
| 21 | autoclip | None for MVP | Media worker unrelated to CRM workflow |
| 22 | t3code | Developer tooling only | 2,671 commits behind in prior snapshot; high drift |
| 23 | claude-mem | Not CRM core | Memory/privacy review; do not store customer records |
| 24 | plannotator | Approval UX reference | 2,449 commits behind in prior snapshot; review before reuse |
| 25 | DeepTutor | None for MVP | Knowledge/tutor adapter unrelated to client pipeline |
| 26 | impeccable | Design guidance only | Reference, not runtime dependency |
| 27 | gatherpress | None | GPL-2.0 specialist review; WordPress plugin boundary |
| 28 | minimind | None for MVP | Model/weights/data rights separate; research only |
| 29 | OpenMausBot | Low; optional support bot later | NOTICE attribution and 2,067-commit drift review |
| 30 | instagram-agent-skill | None for CRM core | Duplicate module; social actions require separate permission |

## 6. Recommended CLIENTFLOW architecture boundary

Use the CLIENTFLOW product itself as the owner of its domain and data. Keep the product narrow:

- **Core domain:** Workspace, Membership, Client, Company, Lead/Opportunity, PipelineStage, Task, Activity and AuditEvent.
- **Security boundary:** server-side identity and authorization; workspace-scoped queries; cross-tenant denial tests.
- **Persistence:** relational schema and migrations; backup, export, retention and deletion policy.
- **User interface:** responsive client list/profile, pipeline board, follow-up queue and activity timeline.
- **Integration boundary:** documented API/events only after the CRM core is stable. Command Center and Publishing Website remain separate clients/services.
- **Optional external tools:** no Firecrawl, agent-browser or n8n in the first MVP.

### Product sequence

1. Treat #05 as a behavioral reference and extract acceptance criteria, not as production-ready SaaS code.
2. Confirm CLIENTFLOW's product decisions D-01 through D-08 and its technology stack.
3. Build workspace isolation and persistence before accepting real customer records.
4. Implement contacts, leads, pipeline, tasks and activity history with tests.
5. Add import/export, audit, retention and deletion tests.
6. Only then assess optional integrations individually.

## 7. Next audit work

- **Batch 2 (11–20):** pin current source SHAs; inspect full license/NOTICE, upstream delta, manifests/lockfiles, executable permissions and duplicate modules. Prioritize OpenClaw, Plugins, Stitch Skills, Security Audit Skill and CLI-Anything stop conditions.
- **Batch 3 (21–30):** pin current source SHAs; inspect model/data/media rights, privacy, notices, external actions and stale fork divergence.
- Reconcile old commit-behind figures with live upstream comparisons before relying on them.
- Produce one candidate dossier per resource only when source evidence has actually been inspected.
- No candidate moves from HOLD without explicit per-resource Owner approval.

## 8. Safety and execution record

| Action | Result |
|---|---|
| Canonical 30-candidate registry fetched | PASS |
| Candidate count and batch structure parsed | PASS — 30 / 3 × 10 |
| Batch 1 candidate fit classification | PASS — 10/10 |
| First-party Command Center / Publishing / SaaS README + LICENSE inspected | PASS |
| SaaS CRM source and test inspected | PASS |
| PR #23 current state | PASS — merged |
| PR #23 associated CI runs | PASS — 2 completed/success |
| Batch 1 external fork root files / licence evidence | PARTIAL — see per-candidate details |
| Full dependency/SBOM audit | NOT TESTED |
| Security/vulnerability scan | NOT TESTED |
| Browser end-to-end / tenant isolation | NOT TESTED |
| Batch 2/3 deep source review | NOT STARTED |
| Any source code copied or transferred | NO |
| Any upstream repository modified | NO |
| Any Actions workflow dispatched by this audit | NO |
| Any paid service or external integration enabled | NO |

**Decision:** Candidate #05 is the only current high-fit source for CLIENTFLOW, and it is a local-only CRM MVP reference. Continue Batch 2 and Batch 3 review before any resource promotion. All 30 remain HOLD until their individual gates and Owner approvals are satisfied.

---

**TRTT VOYAGE — Truth First. Evidence Before Claims.**  
**OWNER: ABU TAHER · AI: AUDIT / PR PREPARER · OWNER MERGES**
