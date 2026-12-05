# Private Vault Security Hardening Checklist

This checklist distinguishes repository code changes from GitHub account/repository settings. Check an item only after a live verification.

## Repository controls
- [x] Repository visibility confirmed PRIVATE on 2026-12-05.
- [x] Proprietary project license added; third-party licenses remain separate.
- [x] Security reporting policy added.
- [x] CODEOWNERS file added (owner review is not enforced until branch rules require it).
- [x] Secret/credential ignore patterns added.
- [x] Read-only secret-hygiene workflow added.
- [x] GitHub Actions dependency update schedule added.
- [x] Existing workflow actions pinned to verified upstream commit SHAs.
- [ ] CI workflow completes successfully on GitHub.
- [ ] Historical Git history and all existing tracked files receive a dedicated secret scan.
- [ ] Asset provenance for every imported image, font, icon, logo and code fragment is documented.

## GitHub repository settings — owner action required
Open the private repository on GitHub, then Settings:

1. **General / Danger Zone:** confirm visibility remains Private. Do not change visibility as part of this checklist.
2. **Collaborators and teams:** remove unknown or unnecessary collaborators; grant the minimum role needed. Review pending invitations.
3. **Branches / Rulesets:** create an active ruleset targeting the default branch `main`:
   - Require a pull request before merging.
   - Require at least one approval from the designated owner/reviewer.
   - Require CODEOWNERS review.
   - Dismiss stale approvals when new commits are pushed.
   - Require all selected status checks to pass before merging.
   - Require branches to be up to date before merging.
   - Block force pushes and branch deletion.
   - Apply rules to administrators where the UI permits and the owner intends.
4. **Code security and analysis / Secret scanning:** enable secret scanning and push protection if available for this repository and plan.
5. **Dependabot:** enable vulnerability alerts and security updates if available. The committed dependabot.yml only configures version-update PRs; it does not itself switch on alerts.
6. **Actions / General:** set default workflow permissions to read repository contents; require approval for external contributions where appropriate. The workflow in this repository explicitly requests read-only contents permission.
7. **Private vulnerability reporting:** enable it if available.
8. **Owner account security:** enable two-factor authentication or passkeys; review active sessions, SSH keys, personal access tokens, OAuth authorizations and GitHub App installations. Revoke unknown or unused credentials.
9. **Backups:** keep an encrypted backup in a separately controlled location and perform an isolated restore test. Record checksum, date, restore result and missing files. Do not store recovery secrets in this repository.

## Verification record

As of 2026-12-05:
- Private visibility: PASS.
- Default branch metadata reports `protected=false`: branch protection is not active.
- Branch protection/ruleset administration: BLOCKED for the current GitHub connection.
- Secret scanning, push protection, Dependabot alerts, owner 2FA, collaborator review, historical secret scan and isolated restore: NOT TESTED.

A private repository is not automatically a secure vault. This checklist must be completed and evidenced before claiming hardened operational security.
