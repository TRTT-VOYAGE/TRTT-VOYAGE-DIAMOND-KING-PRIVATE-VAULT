# 👑💎 Vault Operating Guide — The Other Eight Repositories

**Document status:** Operating contract / design baseline  
**Last verified:** 2026-12-05  
**Control plane:** [DR-DK SOVEREIGN AI OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS)  
**Continuity layer:** [Diamond King Private Vault](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT)

> The Vault remembers and preserves verified context. The OS-AI governs and routes work. Each repository remains an independent source of truth.

This guide defines how the Private Vault is to support work across the other eight designated repositories. It is an operating contract, not proof that autonomous cross-repository execution is already live. Every integration and action must be tested and reported with evidence.

---

## 1. The nine-repository boundary

The nine repositories are identified by the immutable GitHub repository ID plus the exact `owner/name`. A repository name, nickname, README link, or similar-looking project is never enough to authorize a write.

| Repository ID | Exact repository | Visibility at verification | Role in the unified OS |
|---:|---|---|---|
| `1475803227` | [TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Private | **Governance/control plane:** policy, identity registry, routing contract, orchestration rules, readiness evidence |
| `1471727658` | [TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-) | Public | **Operator command desk:** trigger UI, navigation, owner-facing commands and evidence views |
| `1474749756` | [TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-) | Public | **Learning/journey record:** milestones, learning notes and human–AI project history |
| `1475402329` | [TRTT-VOYAGE/DR-DK-SAAS-NEW](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW) | Private | **Independent SaaS portfolio:** browser tools and separately scoped product work |
| `529331693` | [TRTT-VOYAGE/ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | Public | **Founder profile:** public-safe biography, portfolio and verified professional evidence |
| `1474891277` | [TRTT-VOYAGE/DK-IDEAS-GODOWN](https://github.com/TRTT-VOYAGE/DK-IDEAS-GODOWN) | Private | **Ideas warehouse:** private concepts, research intake and prioritization |
| `1397728099` | [TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE) | Public | **Website/content:** reviewed TRTT Voyage website assets, article drafts and publishing handoff |
| `1471725091` | [TRTT-VOYAGE/TRTT-VOYAGE-ALL-BACK-UP](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-BACK-UP) | Private | **Backup copy:** recovery candidate only; never the canonical source of truth |

The ninth repository—the Private Vault itself—is `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT`, ID `1471738231`, private. Its role is continuity, approved decisions, recovery guidance and evidence pointers.

**Verification note:** visibility and repository identities above were checked against GitHub metadata on 2026-12-05. Recheck live metadata before every new write. Visibility does not prove access-control quality, backup integrity, or runtime integration.

## 2. Authority and responsibility split

| Component | May do | Must not claim or do |
|---|---|---|
| Private Vault | Preserve approved context, dated decisions, recovery procedures, evidence links and operational boundaries | Act as a credential vault, silently fan out writes, or claim to be the runtime orchestrator |
| DR-DK OS-AI | Resolve repository identity, enforce policy, plan/routе scoped work, track PR/test evidence and coordinate approved workflows | Override repository-specific rules, infer ambiguous targets, or bypass required checks |
| Command Center | Present owner-facing triggers and status information | Imply a trigger works unless the underlying workflow has passed a live test |
| Target repository | Own its code, issues, branches, tests, PRs and product-specific decisions | Borrow another repository's identity, history or readiness score |
| Owner | Set priorities and approve sensitive actions | Be asked to paste secrets into chat |

The OS-AI is the intended control plane. The Vault is a continuity and audit-support layer. A README cannot create a GitHub integration, grant permissions, trigger workflows, or enable cross-repository execution.

## 3. One-prompt task lifecycle

For each new instruction, the operator/agent must perform the following sequence:

1. **Parse the request.** Extract the intended outcome, scope, constraints, risk and whether more than one repository is explicitly required.
2. **Resolve identity.** Match the exact repository ID and full name against the OS-AI registry and live GitHub metadata. If the match is ambiguous, stop and ask one focused clarification.
3. **Check authority.** Confirm the connected GitHub integration has the necessary access. Do not treat a README link or prior access as current permission.
4. **Read context.** Consult the relevant Vault decision/memory entries and the target repository's own README, rules, open PRs, branch state, tests and existing integrations.
5. **Choose scope.** Default to one target repository per task. Cross-repository work requires an explicit owner instruction and a per-repository task manifest.
6. **Create a feature branch.** Never commit assistant-authored changes directly to `main`.
7. **Implement and test.** Make the smallest complete contribution; run relevant tests and report exact commands/results.
8. **Review and read back.** Inspect the complete diff, changed-file list, branch head and resulting file contents from GitHub.
9. **Open a PR.** Include scope, risks, test evidence, known gaps and rollback/recovery notes where relevant.
10. **Merge only when authorized.** Respect the target repository's own approval rules, required reviews, branch protections and checks. Never bypass them.
11. **Verify after merge.** Read the merged commit and files from the target repository's default branch.
12. **Record evidence.** Append a dated Vault memory entry containing repository ID, exact name, branch, commit, PR, tests, read-back and blockers. Keep each target's evidence distinct.

Every stage is evidence-driven. If a tool, permission, test runner or external service is unavailable, mark the relevant item **NOT TESTED** or **BLOCKED**.

## 4. Cross-repository task manifest

A task that explicitly spans more than one repository must first be decomposed into independent work packages. Record at least:

```yaml
task_id: owner-supplied-or-generated-reference
owner_instruction: exact instruction reference
repositories:
  - repository_id: 1475402329
    full_name: TRTT-VOYAGE/DR-DK-SAAS-NEW
    purpose: explicitly scoped deliverable
    allowed_paths:
      - docs/example.md
    prohibited_actions:
      - production deployment
    branch: feature/task-id
    tests:
      - exact command or named check
    pull_request: pending
    status: NOT_STARTED
  - repository_id: 1475803227
    full_name: TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS
    purpose: separately scoped registry or orchestration update
    allowed_paths:
      - registry/example.json
    prohibited_actions:
      - unrelated repository edits
    branch: feature/task-id
    tests:
      - exact command or named check
    pull_request: pending
    status: NOT_STARTED
```

The example is illustrative, not an instruction to edit those paths. Replace every placeholder with a verified target-specific scope before work. Each repository receives its own branch, PR, test report and read-back. A failure in one repository must not be hidden by a success in another.

## 5. Data flow and privacy rules

- Move only the minimum context needed for a task. Prefer a Vault evidence link or a short approved summary over copying private files.
- Never copy Vault-only notes, private family information, credentials, recovery codes, tokens, private keys, session cookies or secrets into public repositories, public issues, public workflows or public artifacts.
- Public repositories receive only content explicitly suitable for public release.
- Private-to-public disclosure requires explicit Owner approval and a content/provenance review.
- Do not use the backup repository as a write target for ordinary product work. It is not the canonical source of truth.
- Do not synchronize whole repositories automatically. No silent mirror, bulk copy, mass branch creation or write fan-out.
- Preserve third-party license notices, attribution and provenance.
- Keep personal/sensitive data out of Git unless there is a clear, approved necessity; secrets must never be committed.

## 6. Repository-specific operating instructions

### A. DR-DK SOVEREIGN AI OS — governance
Use this repository for identity registry, policy, task routing contracts, readiness rubric and orchestration documentation/code. It is the place to define system-wide rules. Do not store Vault-only personal material here. A policy change must not be described as a live runtime feature until an end-to-end test proves it.

### B. Command Center — operator interface
Use it for owner-facing triggers, menus, navigation and status presentation. Every button/trigger must map to a documented action and a tested workflow. A visual button without a working backend is **PLANNED**, not operational.

### C. Learning Journey — human–AI history
Use it for learning milestones, project journey notes and retrospective records. Store only approved, useful summaries; do not copy credentials, private Vault records or raw sensitive conversations.

### D. DR-DK-SAAS-NEW — product portfolio
Treat each SaaS/tool as a separately scoped product with its own acceptance criteria, tests, license/provenance review and security boundary. Do not combine independent products or imply authentication, billing, cloud storage, multi-user access or production readiness unless implemented and tested.

### E. ABU-TAHER — public founder profile
Only publish verified, public-safe founder information and evidence. No private Vault content, unverified metrics, invented employment claims, or confidential roadmap details.

### F. DK-IDEAS-GODOWN — private idea intake
Use for private concepts, research notes and prioritization. An idea is not an approved implementation. Promote an idea into a target repository only after scope, owner direction and repository identity are explicit.

### G. ALL-LIVE — website and content
Use for reviewed website assets, original sourced article drafts and publishing handoff. Draft creation is not publication. Live Blogger/site publishing and production deployment require their own explicit approval and tested integration.

### H. ALL-BACK-UP — recovery copy
Do not use as a second development branch or canonical project store. Backup readiness requires an independent copy, integrity checks, an isolated restore test and documented recovery evidence. A successful GitHub clone alone is not proof of recoverability.

## 7. Mandatory safety gates

Stop and report **WAITING FOR OWNER** before:
- Deleting or overwriting protected assets or historical records.
- Changing repository visibility, collaborators, permissions, secrets, security settings, branch rules or account access.
- Publishing live content, deploying production code, changing DNS/domain routing or billing.
- Restoring over a live source or replacing a backup.
- Sharing private Vault data with a public destination.
- Expanding a task to repositories not named in the approved scope.

Never request secrets in chat. Never bypass branch protection, required checks, review requirements or merge queues. If repository-specific rules require explicit Owner approval, that rule wins over a general workflow preference.

## 8. Evidence and status vocabulary

| Status | Meaning |
|---|---|
| **PASS** | A real check or action succeeded and direct evidence is available |
| **FAIL** | A real check ran and failed |
| **NOT TESTED** | No real test was performed |
| **BLOCKED** | Permission, dependency, service or platform restriction prevents completion |
| **WAITING FOR OWNER** | An Owner decision or action is required |
| **PLANNED** | Documented intent; not implemented or verified |

Never infer integration readiness from a merged README, workflow file, registry entry, badge, mock UI or successful documentation build.

## 9. Readiness measurement

Score every repository separately using the same evidence rubric:

- Governance and repository controls: **10 points**
- Executable capability: **25 points**
- Automated verification: **20 points**
- Cross-repository integration: **25 points**
- Live operational proof: **20 points**

A planned feature earns no implementation or integration points. Documentation may clarify governance but does not prove runtime capability. Overall nine-repository readiness is the sum of the nine scores divided by 900. Keep historical scores with their audit date; do not silently rewrite old baselines.

## 10. Current integration boundary

As of 2026-12-05:
- All nine designated repository IDs, exact names, default branches, visibility and non-archived states were read from live GitHub metadata.
- The Private Vault security baseline workflow ran successfully on the merged PR #15 commit.
- This guide documents the intended control and routing contract.
- **One-prompt cross-repository orchestration: NOT TESTED end-to-end.**
- Automatic task fan-out, cross-repository writes, shared runtime identity, autonomous approval and live product integrations: **NOT CLAIMED**.
- Main-branch protection was reported enabled only for ALL-LIVE among the nine at the latest branch metadata check; the other eight reported `protected=false`. Recheck before each write.
- Private Vault collaborator, account 2FA, secret-scanning, historical-secret and isolated backup/restore audits remain separate checks; see [SECURITY.md](SECURITY.md) and [the security checklist](docs/SECURITY-HARDENING-CHECKLIST.md).

## 11. Session closeout template

Every completed task should leave an evidence record with:

- Target repository ID and exact full name
- Task scope and Owner instruction reference
- Feature branch and base SHA
- Changed files and commit SHA
- PR URL and current merge state
- Exact test commands and results
- Diff review and GitHub read-back result
- External integration evidence or **NOT TESTED**
- Blockers and Owner actions
- Next executable task

**Operating principle:** one instruction may initiate a workflow, but it never removes repository boundaries, evidence requirements or Owner authority.

---

<div align="center">

**👑💎 DIAMOND KING × TRTT VOYAGE**

**One Owner · One governance plane · Nine independent repositories · Evidence before claims**

🦅🔥 RISE FROM ASHES 🔥🦅

</div>
