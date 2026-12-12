# Pure Code and Commit Measurement Rules

**Status:** Measurement policy proposal.  
**Target:** Up to 1,000,000 lines of first-party Pure Code over the platform lifecycle.  
**Current implementation count:** NOT MEASURED.

## What counts

Count only necessary, maintainable first-party application code and first-party automated tests that implement or verify product behavior. Report application LOC and test LOC separately.

Potentially count:
- authored backend and frontend source;
- domain logic, API and integration adapters;
- database migrations and schema definitions;
- security and authorization implementation;
- first-party unit, integration, contract and end-to-end tests.

Do not count:
- generated code, generated clients or build output;
- vendor/dependency folders, copied upstream code or forks;
- minified bundles, lockfiles, binaries, assets and snapshots;
- duplicate files, dead code, placeholder scaffolding or meaningless comments;
- documentation, configuration-only files and test fixtures as application LOC.

Third-party code must remain separately attributed and must never be relabelled as first-party Pure Code.

## Measurement method

At each release, record:
- exact repository and commit SHA;
- included paths and excluded paths;
- language-aware LOC tool and version;
- application LOC, test LOC, generated LOC and third-party LOC separately;
- duplicate/dead-code exclusions;
- diff from prior release.

Use a reproducible script/configuration committed with the project. Manual estimates are not PASS evidence.

## Commit integrity

A commit is a reviewable unit of change, not a quota. Each commit should have one coherent purpose, a meaningful message, relevant tests and traceability to an acceptance criterion or defect.

Do not split trivial edits merely to inflate commit totals. Do not combine unrelated changes into a giant commit. A high commit count does not prove quality.

## One-million-line ambition

One million LOC is a long-range planning ceiling, not a required minimum. If complete, secure and maintainable functionality needs fewer lines, fewer lines are correct. Code size never overrides simplicity, safety, maintainability or cost.

## Reporting template

| Metric | Value |
|---|---|
| Release candidate SHA(s) | NOT RECORDED |
| First-party application LOC | NOT MEASURED |
| First-party test LOC | NOT MEASURED |
| Third-party LOC | NOT MEASURED |
| Generated LOC | NOT MEASURED |
| Exclusion rules version | NOT IMPLEMENTED |
| Measurement reproducibility | NOT TESTED |

**Truth status:** policy only; no LOC measurement has been run.