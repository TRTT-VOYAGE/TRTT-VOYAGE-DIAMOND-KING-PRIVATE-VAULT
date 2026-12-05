# Private Project Protection Rules

## Immutable and protected assets
- Treat `diamond-king-v7-final.html` as an immutable reference file. Never edit, overwrite, rename, move, delete, or publish over it.
- Preserve historical master documents and prior command records. Add a new version or dated addendum instead of replacing history.
- The active TRTT master work order is `docs/trtt-voyage-diamond/DR-TRTT-MASTER-004-DIAMOND-RAJA-MASTER-WORK-ORDER.md` on the designated feature branch. Older master versions remain historical records.

## Approval gates
Explicit owner approval is required before:
- Merging any change into Main.
- Publishing a Blogger post live.
- Deploying to production.
- Changing DNS, domain routing, account permissions, repository visibility, or security settings.
- Replacing an existing theme or production asset.

## Secret handling
Never store or request:
- SSH/GPG private keys
- Passphrases, passwords, API tokens, OAuth tokens, recovery codes, cookies, or session credentials

Public keys may be documented only when there is a clear operational need. Keep private keys on the user's device.

## Safe development
- Inspect the target branch and existing file before any edit.
- Work on a feature branch.
- Prefer additive new files and append-only logs.
- Never run destructive commands or delete repository assets.
- Do not claim a write, test, backup, or deployment succeeded without a returned result and a verification read-back.

## Incident response
If an unexpected file, branch, or permission state is found, stop before modifying it. Record the observed state and request owner direction for the protected action.


## Security hardening baseline
- Keep the repository private and review collaborator access periodically.
- Never commit secrets; use GitHub Actions secrets only for workflows that genuinely need them. Never print secret values in logs.
- Use the repository's read-only secret-hygiene workflow as a supplementary check, not as a substitute for GitHub secret scanning or manual review.
- Require pull requests, owner review, and passing status checks on the default branch through GitHub branch rules. CODEOWNERS alone does not enforce approval.
- Enable GitHub secret scanning and push protection where available; enable Dependabot alerts and security updates.
- Keep GitHub Actions permissions read-only by default and pin third-party actions to reviewed commit SHAs.
- Enable two-factor authentication or passkeys on the owner account; review sessions, SSH keys, personal access tokens, OAuth apps, and GitHub App installations.
- Keep an encrypted, independently stored backup and periodically test an isolated restore. A GitHub clone or second repository is not sufficient proof.
- Review license/provenance before importing any external code, image, font, icon, or design asset.

## Current verification boundary (2026-12-05)
- Repository visibility PRIVATE: **PASS** (live repository metadata).
- Default branch protection: **NOT ENABLED** (GitHub branch metadata reports protected=false).
- Branch-protection/ruleset administration: **BLOCKED** for this connection; owner must configure and verify in GitHub settings.
- Secret scanning, push protection, Dependabot alerts, 2FA, collaborator inventory, and isolated backup restore: **NOT TESTED**.
- The custom scanner is supplementary and cannot detect every secret or remove credentials already present in Git history.
