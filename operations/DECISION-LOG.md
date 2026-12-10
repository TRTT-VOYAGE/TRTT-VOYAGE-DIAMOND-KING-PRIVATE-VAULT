# Append-Only Decision Log

This log is append-only. Add new dated entries below; do not rewrite or remove earlier entries.

## 2026-11-25 — Repository architecture baseline
- Decision: Keep a public-safe handbook separate from a private operational vault.
- Public repository: `Cocvghuj/trttvoyage-diamond-king-chatgpt-6`.
- Private repository: `Cocvghuj/trtt-diamond-king-private-vault`.
- Reason: Reusable public documentation should not expose private project state, while operational memory and recovery notes should remain private.
- Decision: Build on feature branches, not Main.
- Public branch: `feature/diamond-king-command-center-v1`.
- Private branch: `feature/diamond-king-private-vault-v1`.
- Decision: GPG signing is optional and is not a blocker for repository work.
- Approval boundary: No Main merge, live publishing, production deployment, DNS change, or security/visibility change without explicit owner approval.


## 2026-12-10 — 13-repository master blueprint
- Decision: Maintain one private master blueprint in the Private Vault for the Owner-designated 13-repository portfolio.
- Sources: TheRules pre-portal README archive, current TheRules governance documents, the existing Vault operating guide and the Ideas Godown registry.
- Live metadata snapshot: all 13 named repositories returned GitHub metadata; all were owned by TRTT-VOYAGE, fork=false, default branch main and not archived; 10 public and 3 private at inspection time.
- The blueprint records portfolio roles, product-release lifecycle, design/technology standards, multilingual website direction, headless publishing boundaries, GitHub SEO Spider Web, provenance gates, cross-repository GitOps and release readiness.
- The previous eight-repository operating guide is retained as historical reference and is not the current 13-repository inventory.
- Authority correction: AI prepares PRs; Owner reviews and merges. No AI merge authority.
- Privacy warning: TheRules/docs/archive/README-PRE-PORTAL-2026-12-10.md remains in a public repository; an archive directory does not make it private. This change does not alter that file or its Git history.
- Status: documentation blueprint created on a feature branch; product inventory, source audits, runtime integrations and production readiness remain NOT TESTED / NOT VERIFIED.
