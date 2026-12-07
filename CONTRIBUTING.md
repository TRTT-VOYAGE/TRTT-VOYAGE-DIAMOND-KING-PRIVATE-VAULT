# Contributing to the Diamond King Private Vault

This repository stores **private continuity, governed project memory and recovery guidance**. Contributions must preserve confidentiality, integrity and the append-only history of recorded decisions.

## 1. Authority and repository boundary

- The Owner retains final authority over private memory, access, retention and recovery decisions.
- This repository is not a public knowledge base or a general-purpose secret store.
- Work only within the explicitly approved task and this repository.
- Do not export, publish, mirror or copy vault content to another repository or external service without separate Owner approval.

## 2. Required GitOps workflow

1. Inspect the current branch, relevant files and existing history before editing.
2. Create a feature branch from the latest `main`.
3. Make one coherent change per pull request.
4. Keep changes minimal and preserve unrelated records.
5. Run relevant validation and record exact commands and outcomes.
6. Inspect the complete diff and read back every changed file from the branch.
7. Request Owner review. Merge only after approval and required checks.
8. Never push directly to `main`, force-push, rewrite history or bypass required checks.

## 3. Memory and audit integrity

- Treat established memory logs and decision records as append-only unless the Owner explicitly authorizes a correction procedure.
- Add dated entries; do not silently rewrite, reorder or remove historical entries.
- Distinguish observed facts from assumptions, proposals and unresolved questions.
- Record repository, branch, commit SHA, PR, validation evidence and timestamp when documenting engineering work.
- Use `PASS`, `FAIL`, `NOT TESTED` or `BLOCKED` accurately. A plan is not evidence of completion.

## 4. Sensitive information

Never commit:
- Passwords, API keys, access tokens, private keys or recovery codes
- Authentication cookies, session exports or unredacted environment files
- Personal identity records or private family information unless the Owner has explicitly approved the exact data and purpose
- Confidential third-party material without authorization

Use secret-management systems for credentials; examples must use clearly fake placeholders. If sensitive data is exposed, stop, limit further propagation and notify the Owner without copying the secret into reports.

## 5. Recovery and deletion safeguards

- Do not delete, overwrite, compact or rewrite memory and recovery history as routine maintenance.
- Do not claim that a backup or restore is successful merely because a file exists.
- Record source identity, source SHA, backup SHA, integrity result, restore environment and test outcome for recovery work.
- Destructive cleanup, retention changes, access changes and restore operations require separate explicit Owner approval.

## 6. Pull request checklist

- [ ] One approved task scoped to this repository
- [ ] No credentials or unapproved personal/confidential data
- [ ] Historical memory preserved; new records appended where applicable
- [ ] Validation commands and results documented
- [ ] Diff inspected and changed files read back
- [ ] Owner review and required checks complete before merge

Confidentiality, provenance and truthfulness take priority over convenience.
