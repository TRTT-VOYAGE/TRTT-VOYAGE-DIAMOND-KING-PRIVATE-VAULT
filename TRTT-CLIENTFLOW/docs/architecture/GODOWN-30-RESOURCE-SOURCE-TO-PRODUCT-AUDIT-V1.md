# TRTT-CLIENTFLOW — Godown 30-Resource Source-to-Product Audit v1

**Owner:** Abu Taher  
**Prepared:** 2026-12-12  
**Status:** BATCH 1–3 SOURCE-TO-PRODUCT TRIAGE COMPLETE · DEEP SECURITY / DEPENDENCY REVIEW PENDING  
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

## 5. Batch 2 — source evidence and CLIENTFLOW fit (11–20)

### 11 — openclaw
- Fork of `openclaw/openclaw`; current `main` SHA: `94ae31d8491dc0f3215f2acc94ee70032e5776e4`.
- Root README, MIT LICENSE, SECURITY policy, Dockerfile, docker-compose, package.json and pnpm-lock presence inspected. Package metadata is large (158 KB); package version 2026.11.10.
- Prior registry snapshot reported 4,084 commits behind; current divergence was not recomputed.
- Product fit: no CLIENTFLOW MVP need; general agent runtime introduces unnecessary privileged tool/network/data access.
- Disposition: **HOLD — NO CLIENTFLOW RUNTIME USE**. If separately justified later, isolate runtime, review all tools/permissions, credential boundaries, network egress, plugins and full dependency graph.

### 12 — superpowers
- Fork of `obra/superpowers`; current `main` SHA: `22f0b463e7a5e579904dd6211a520321035526f7`.
- Root README, MIT LICENSE and package.json inspected; package version 7.0.2. README describes a software-development methodology for coding agents.
- Prior registry snapshot reported upstream-equal; current divergence was not recomputed.
- Product fit: development process/skill reference only, not a customer-facing CRM dependency.
- Disposition: **REFERENCE ONLY — NO PRODUCT RUNTIME IMPORT**. Any skill adaptation requires attribution, instruction/prompt safety review and separate approval.

### 13 — plugins
- Fork of `cursor/plugins`; current `main` SHA: `b7b93c36be9bcc36a74db438e0fd385d660bc559`.
- Root README identifies official Cursor plugins for developer tools, frameworks and SaaS products. Root LICENSE, LICENSE.md and NOTICE were not found in inspected paths.
- Prior registry snapshot reported 59 commits behind; current divergence was not recomputed.
- Product fit: none for CLIENTFLOW.
- Disposition: **BLOCKED — MISSING ROOT LICENSE / RIGHTS NOT ESTABLISHED**. Do not copy plugin code, manifests, prompts or assets.

### 14 — diagram-design
- Fork of `cathrynlavery/diagram-design`; current `main` SHA: `795eec47fd376e5dda0b9e056a49520060cd2f13`.
- Root README, MIT LICENSE and SECURITY policy inspected. README describes editorial diagram creation.
- Prior registry snapshot reported 22 commits behind; current divergence was not recomputed.
- Product fit: optional documentation/architecture diagram reference only; not a CRM runtime dependency.
- Disposition: **REFERENCE ONLY**. Any reuse of code/assets requires full dependency and asset provenance review.

### 15 — stitch-skills
- Fork of `google-labs-code/stitch-skills`; current `main` SHA: `75f4696f162000fb69fca6a31489b5b21d47a506`.
- Root README, Apache-2.0 LICENSE and SECURITY policy inspected. README identifies Google Stitch design skills/plugins.
- Prior registry identifies an exact duplicate module already present in Godown.
- Product fit: at most design workflow reference; no CRM data or runtime function.
- Disposition: **DUPLICATE — DO NOT IMPORT A SECOND COPY**. Reconcile against the existing Godown module only.

### 16 — opensre
- Fork of `Tracer-Cloud/opensre`; current `main` SHA: `d3d0af888005dd6ed29cb5a5ec7223c6150b1fdf`.
- Root README, Apache-2.0 LICENSE, Dockerfile, SECURITY policy and pyproject.toml inspected. README describes an agent for CI/CD reliability. Python requirement is >=3.12; declared dependencies include python-dotenv and google-api-python-client, with additional dependency constraints.
- Prior registry snapshot reported 21 commits behind; current divergence was not recomputed.
- Product fit: operations/CI reliability only, not client workflow functionality.
- Disposition: **REFERENCE ONLY — OUTSIDE CLIENTFLOW MVP**. Do not grant it access to customer data or production credentials. Full dependency and executable action review pending.

### 17 — nginx
- Fork of `nginx/nginx`; current `master` SHA: `0e0c6edd90593a43d05ef921c046cf284035b1ed`.
- Root README and BSD-2-Clause license inspected; repository is a web server codebase.
- Prior registry snapshot reported 5 commits behind; current divergence was not recomputed.
- Product fit: infrastructure/edge-server reference only. CLIENTFLOW should not vendor a web server implementation.
- Disposition: **CONFIGURATION REFERENCE ONLY**. Hosting, TLS, reverse proxy and security configuration require a separately maintained deployment design.

### 18 — security-audit-skill
- Fork of `cloudflare/security-audit-skill`; current `main` SHA: `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`.
- Root README and MIT LICENSE inspected. README describes a coding-agent security auditor using reconnaissance, coverage-led hunting, candidate validation and structured output.
- Prior registry identifies an exact duplicate module already present in Godown.
- Product fit: internal security-process reference only, not CRM runtime.
- Disposition: **DUPLICATE — DO NOT IMPORT A SECOND COPY**. Any use of security-audit instructions must be reviewed as untrusted tooling and cannot replace independent security testing.

### 19 — CLI-Anything
- Fork of `HKUDS/CLI-Anything`; current `main` SHA: `34f519533bc175d2fe287ab8316b0dd99bb9cc43d`.
- Root README and Apache-2.0 LICENSE inspected. README describes exposing desktop/software capabilities through agent-native CLIs. Root SECURITY policy is present. No root `requirements.txt` was found; full language-specific manifests were not enumerated.
- Prior registry snapshot reported upstream-equal; current divergence was not recomputed.
- Product fit: none for core CRM. Potential future isolated operator tooling only.
- Disposition: **HOLD — NO CLIENTFLOW RUNTIME USE**. Any future adapter requires command allowlists, sandboxing, least privilege, output validation and human approval for state-changing actions.

### 20 — openvino
- Fork of `openvinotoolkit/openvino`; current `master` SHA: `ca3fdc5da6c8d24d8324c4b2542a850cd39604f6`.
- Root README and Apache-2.0 LICENSE inspected. Root pyproject.toml requires Python >=3.11 and declares NumPy and CMake constraints; native/runtime components and model artifacts need separate review.
- Prior registry snapshot reported 127 commits behind; current divergence was not recomputed.
- Product fit: none for CLIENTFLOW MVP; optional isolated inference research only if a validated AI use case exists.
- Disposition: **REFERENCE ONLY — NO MODEL RUNTIME IN MVP**. Model weights, datasets, hardware requirements and downstream dependencies have separate rights/security considerations.

## 6. Batch 2 result

| Candidate | CLIENTFLOW fit | Current disposition | Deep review state |
|---|---|---|---|
| 11 OpenClaw | None for MVP | Hold; isolated runtime only if justified | README, MIT, SECURITY, package/Docker evidence; full dependency/security review pending |
| 12 Superpowers | Dev workflow only | Reference | README, MIT, package metadata |
| 13 Plugins | None | Blocked missing license | README present; no root LICENSE/NOTICE |
| 14 Diagram Design | Documentation only | Reference | README, MIT, SECURITY |
| 15 Stitch Skills | Design reference only | Duplicate; no second import | README, Apache-2.0, SECURITY |
| 16 OpenSRE | CI/CD operations only | Reference | README, Apache-2.0, SECURITY, pyproject |
| 17 NGINX | Infrastructure only | Config reference | README, BSD-2-Clause |
| 18 Security Audit Skill | Security process only | Duplicate; no second import | README, MIT |
| 19 CLI-Anything | None for MVP | Hold; sandbox only if later approved | README, Apache-2.0, SECURITY; dependency inventory incomplete |
| 20 OpenVINO | None for MVP | Research reference | README, Apache-2.0, pyproject |

**Batch 2 source-to-product classification: 10/10.** Root README/license and selected manifest evidence were inspected as recorded above.  
**Full legal clearance: 0/10. Security review: 0/10. Dependency/SBOM review: 0/10. Code transfer: 0/10.**

## 7. Batch 3 — source evidence and CLIENTFLOW fit (21–30)

### 21 — autoclip
- Fork of `zhouxiaoka/autoclip`; current `main` SHA: `559f01900aed62ca8bc9244d7bd7092ab29bd82e`.
- Root README and MIT LICENSE inspected; pyproject.toml inspected. Python >=3.10; declared dependencies include python-multipart and python-jose. Package data includes ONNX models, fonts, lexicons, templates and media assets with separate asset/license files.
- Prior registry snapshot reported 208 commits behind; current divergence was not recomputed.
- Product fit: none for CLIENTFLOW MVP; media generation/processing is unrelated to client pipeline management.
- Disposition: **NO CLIENTFLOW DEPENDENCY**. If a separate media product needs it, audit model/asset licenses, codecs, resource use and the full requirements tree.

### 22 — t3code
- Fork of `pingdotgg/t3code`; current `main` SHA: `9f96e0d9cb52e5c0e1f408c43d81e7a35a80c15f`.
- Root README, MIT LICENSE, package.json and pnpm-lock presence inspected. Package scripts indicate a developer application with server, web and desktop modes, development database migration, metrics, and license synchronization.
- Prior registry snapshot reported 2,671 commits behind; current divergence was not recomputed.
- Product fit: developer tooling only; not a customer workflow module.
- Disposition: **REFERENCE ONLY — NO CLIENTFLOW RUNTIME USE**. Large drift requires a full upstream/local delta review before any separate use.

### 23 — claude-mem
- Fork of `thedotmack/claude-mem`; current `main` SHA: `ad682a38da4cdbd2076451f595adc7db512a626c`.
- Root README, Apache-2.0 LICENSE, NOTICE and package.json inspected. Package version 17.0.2; Node requirement `^20.19.0 || >=22.12.0`; includes SQLite plugin and worker/server scripts.
- Prior registry snapshot reported 213 commits behind; current divergence was not recomputed.
- Product fit: none for CRM data. Persistent memory systems can retain sensitive customer content and require explicit data lifecycle and privacy controls.
- Disposition: **BLOCK FROM CLIENTFLOW CUSTOMER DATA**. Do not feed contact notes, messages, credentials or customer records into a developer-memory system.

### 24 — plannotator
- Fork of `backnotprop/plannotator`; current `main` SHA: `ea1b0ea8bcff8d554eb0a087b482766ab4fa4b42`.
- Root README, SECURITY policy, dual `LICENSE-APACHE` and `LICENSE-MIT` texts, and package.json inspected.
- Prior registry snapshot reported 2,449 commits behind; current divergence was not recomputed.
- Product fit: software-plan review/approval UI reference only; not a CRM approval workflow without separate design.
- Disposition: **REFERENCE ONLY**. Resolve dual-license scope and current upstream drift before any reuse.

### 25 — DeepTutor
- Fork of `HKUDS/DeepTutor`; current `main` SHA: `f6a45d6cc9e1a0c826bea206c9157238d4e131a9`.
- Root README, Apache-2.0 LICENSE, Dockerfiles, Compose files and pyproject.toml inspected. Python requirement >=3.11 and multiple optional modules for server, parsing, video learning and other extensions.
- Prior registry snapshot reported 610 commits behind; current divergence was not recomputed.
- Product fit: no CLIENTFLOW MVP need; it is a learning/knowledge application.
- Disposition: **NO CLIENTFLOW DEPENDENCY**. Any future knowledge feature requires separate data/model/dependency/license review and a distinct service boundary.

### 26 — impeccable
- Fork of `pbakaus/impeccable`; current `main` SHA: `2fc5e1459efbbf06d92c7306517c286bf12490cf`.
- Root README, Apache-2.0 LICENSE, NOTICE.md and package.json inspected. Package version 4.11.1; Node >=18.19.0. NOTICE identifies third-party-derived design content.
- Prior registry snapshot reported 571 commits behind; current divergence was not recomputed.
- Product fit: design vocabulary and coding-agent guideline reference only.
- Disposition: **REFERENCE ONLY**. Preserve NOTICE and third-party attributions; do not make it a runtime dependency.

### 27 — gatherpress
- Fork of `GatherPress/gatherpress`; current `develop` SHA: `f83a804e2583bd53f68e1f6b428b9a8cc756b363`.
- Root README, `license.txt` (GPL version 2), SECURITY policy and package.json inspected. Package version 0.37.0-beta.2; package declares GPL-2.0-or-later and includes WordPress-specific packages and Playwright test tooling.
- Prior registry snapshot reported 59 commits behind; current divergence was not recomputed.
- Product fit: none for CLIENTFLOW; it is a WordPress community/events plugin.
- Disposition: **BLOCKED FOR PRODUCT REUSE PENDING GPL DISTRIBUTION / LINKING REVIEW**. Do not vendor into CLIENTFLOW.

### 28 — minimind
- Fork of `jingyaogong/minimind`; current `master` SHA: `96de8920ad12d888fb5c1c8ab4a42065f4c2ed98`.
- Root README, Apache-2.0 LICENSE and requirements.txt inspected. Requirements pin NumPy 1.26.4; PyTorch/torchvision lines are commented in the inspected requirements file. Model weights and datasets may carry separate terms.
- Prior registry snapshot reported upstream-equal; current divergence was not recomputed.
- Product fit: none for CLIENTFLOW MVP; small-model training/research is unrelated to contact and follow-up workflows.
- Disposition: **RESEARCH REFERENCE ONLY**. No weights, datasets or model-serving dependencies imported.

### 29 — OpenMausBot
- Fork of `milind-soni/OpenMausBot`; current `main` SHA: `46f01612581aee649da4160f5d12e0031864c6972`.
- Root README, Apache-2.0 LICENSE, NOTICE, SECURITY policy and package.json inspected. Package version 0.1.184; Node >=24; includes bot server, companion, MCP and control scripts.
- NOTICE identifies third-party adapted components, including T3 Code, and must be retained/reviewed. Prior registry snapshot reported 2,067 commits behind; current divergence was not recomputed.
- Product fit: no CRM core need; optional support/chat bot only after separate product and channel review.
- Disposition: **HOLD — NOT FOR CLIENTFLOW MVP**. Third-party attribution, bot permissions, external action approval and credential isolation required before any separate use.

### 30 — instagram-agent-skill
- Fork of `Jakeschincariol/instagram-agent-skill`; current `main` SHA: `d03c56bb598be770c60b201f94237e5d1a4268a6`.
- Root README and MIT LICENSE inspected. README describes 13 skills for operating an Instagram account.
- Prior registry identifies an exact duplicate module already present in Godown; prior snapshot reported upstream-equal.
- Product fit: none for CRM core. Social publishing/engagement is a separate, permission-sensitive channel workflow.
- Disposition: **DUPLICATE — DO NOT IMPORT A SECOND COPY**. No automated social actions without separate explicit authorization and platform-policy review.

## 8. Batch 3 result

| Candidate | CLIENTFLOW fit | Current disposition | Deep review state |
|---|---|---|---|
| 21 AutoClip | None for MVP | No dependency | README, MIT, pyproject; model/assets rights pending |
| 22 T3Code | Developer tooling only | Reference | README, MIT, package/lockfile; high drift |
| 23 Claude-Mem | Not customer data | Block from CLIENTFLOW data | README, Apache, NOTICE, package metadata; privacy review pending |
| 24 Plannotator | Plan approval reference | Reference | README, SECURITY, dual license, package |
| 25 DeepTutor | None for MVP | No dependency | README, Apache, Docker/Compose, pyproject |
| 26 Impeccable | Design guidance only | Reference | README, Apache, NOTICE, package |
| 27 GatherPress | None | GPL specialist review | README, GPL-2.0 license, package |
| 28 MiniMind | None for MVP | Research reference | README, Apache, requirements; weights/data terms pending |
| 29 OpenMausBot | Not CRM core | Hold | README, Apache, NOTICE, SECURITY, package |
| 30 Instagram Agent Skill | None for CRM core | Duplicate; no second import | README, MIT |

**Batch 3 source-to-product classification: 10/10.** Root README/license and selected manifest evidence were inspected as recorded above.  
**Full legal clearance: 0/10. Security review: 0/10. Dependency/SBOM review: 0/10. Code transfer: 0/10.**

## 9. All 30 — CLIENTFLOW product-fit routing

The following entries retain the canonical registry's prior route/rights decision and add a CLIENTFLOW fit assessment. All 30 now have source-to-product fit classifications. The depth of file/manifest evidence varies by candidate and is listed in the batch sections; no candidate has passed full security or dependency certification.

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

## 11. Next audit work

- **Batch 2 (11–20):** pin current source SHAs; inspect full license/NOTICE, upstream delta, manifests/lockfiles, executable permissions and duplicate modules. Prioritize OpenClaw, Plugins, Stitch Skills, Security Audit Skill and CLI-Anything stop conditions.
- **Batch 3 (21–30):** pin current source SHAs; inspect model/data/media rights, privacy, notices, external actions and stale fork divergence.
- Reconcile old commit-behind figures with live upstream comparisons before relying on them.
- Produce one candidate dossier per resource only when source evidence has actually been inspected.
- No candidate moves from HOLD without explicit per-resource Owner approval.

## 12. Safety and execution record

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
| Batch 2 source-to-product triage | PASS — 10/10 classified; deep dependency/security review pending |
| Batch 3 source-to-product triage | PASS — 10/10 classified; deep dependency/security review pending |
| Any source code copied or transferred | NO |
| Any upstream repository modified | NO |
| Any Actions workflow dispatched by this audit | NO |
| Any paid service or external integration enabled | NO |

**Decision:** Candidate #05 is the only current high-fit source for CLIENTFLOW, and it is a local-only CRM MVP reference. Continue Batch 2 and Batch 3 review before any resource promotion. All 30 remain HOLD until their individual gates and Owner approvals are satisfied.

---

**TRTT VOYAGE — Truth First. Evidence Before Claims.**  
**OWNER: ABU TAHER · AI: AUDIT / PR PREPARER · OWNER MERGES**
