# Diamond King Private Vault — Continuity and recovery handbook

> **Repository:** TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT  
> **Repository ID:** 1471738231  
> **Visibility checked:** private (2026-12-05)

This is the curated handbook home for this repository. It documents the repository's role and verified operating guidance without claiming that untested integrations or production capabilities are live.

## Handbook

- [Architecture and boundaries](architecture.md)
- [Getting started](getting-started.md)
- [Operating guide](operations.md)
- [Security and privacy](security.md)
- [Troubleshooting](troubleshooting.md)
- [Evidence and change records](evidence.md)

## Existing repository documentation

- [Legacy Wiki Home](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/wiki/Home.md)
- [Access and privacy](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/wiki/Access-and-Privacy.md)
- [Memory continuity](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/wiki/Memory-Continuity.md)
- [Recovery verification](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/wiki/Recovery-Verification.md)
- [Security baseline](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/blob/main/docs/SECURITY-BASELINE.md)


## Preserved legacy Wiki

The existing [Wiki source directory](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT/tree/main/wiki) remains intact. This handbook is the curated MkDocs build surface; legacy pages are not deleted or rewritten.

## Build and preview

From the repository root, install the pinned documentation tool and run:

~~~bash
python -m pip install mkdocs==1.6.1
mkdocs serve
mkdocs build --strict
~~~

The MkDocs site is built only from docs/handbook/. Existing root docs/ and wiki/ files remain preserved as source records.

## Change and evidence rules

Use feature branches and pull requests. Record exact commit SHAs, tests, workflow runs and GitHub read-back. Use PASS, FAIL, NOT TESTED, NOT VERIFIED and BLOCKED accurately.
