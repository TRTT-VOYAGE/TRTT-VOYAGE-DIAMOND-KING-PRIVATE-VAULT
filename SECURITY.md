# Security Policy — Diamond King Private Vault

## Scope
This policy covers this private repository and its documented workflows. It does
not certify the security of the GitHub account, connected devices, third-party
services, or copies outside GitHub.

## Reporting a vulnerability
Do not create a public issue or publish exploit details. Use GitHub's private
vulnerability reporting feature for this repository if it is enabled. Otherwise,
contact the repository owner through a private, authenticated channel and include
a concise description, affected path, impact, and safe reproduction steps.
Do not include live credentials or personal data in a report.

## Response principles
- Acknowledge and triage reports before public disclosure.
- Preserve evidence and avoid destructive testing.
- Rotate/revoke exposed credentials at their issuing service; deleting a file
  from the latest commit does not remove it from Git history.
- Coordinate remediation and disclosure with the repository owner.

## Supported state
The repository is private. GitHub account security, collaborator review,
branch protection, Dependabot alerts, secret scanning, push protection, and
backup restore controls must each be verified in GitHub settings. A private
visibility setting alone does not prove these controls are enabled.

## Safe harbor
Good-faith testing that avoids privacy violations, service disruption, data
exfiltration, persistence, and destructive actions is encouraged. Stop and
report immediately if you encounter real user data or secrets.
