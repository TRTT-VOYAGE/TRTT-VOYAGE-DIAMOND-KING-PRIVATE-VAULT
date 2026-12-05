# Private Vault Security Baseline

## Data boundary
- Keep the repository private and limit access to the Owner and explicitly authorized collaborators/services.
- Do not use the Vault as a general credential store. Store only approved references to secrets held in their issuing service or approved secret manager.
- Do not copy private Vault content into public repositories, public issues, workflow logs or unapproved connected apps.
- Treat imported files and external links as untrusted until provenance and safety are reviewed.

## Repository controls
- Require PR-based changes, least-privilege workflow permissions and verified CI.
- Review CODEOWNERS and ensure required review settings are enabled separately; CODEOWNERS alone does not enforce approval.
- Pin third-party Actions to verified upstream commit SHAs.
- Review collaborators, GitHub Apps, OAuth grants, PATs, SSH keys and account sessions periodically.
- Enable secret scanning/push protection and Dependabot features where available, then verify their actual state.

## Recovery
- Maintain an independent backup with appropriate encryption and access separation.
- Perform an isolated restore test and record source/backup SHAs, integrity results and restore outcome.

## Evidence boundary
Private visibility and a passing repository scanner do not prove historical secrets are absent, external account security, collaborator correctness, off-platform backup or restore readiness. Those controls remain NOT TESTED until evidence is recorded.
