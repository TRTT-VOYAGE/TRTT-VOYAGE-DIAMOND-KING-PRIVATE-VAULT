# Architecture and repository boundaries

## Purpose

This repository is a continuity and recovery reference for the TRTT Voyage / DR-DK collaboration. It has its own access and data boundaries and must not be treated as a general public documentation store.

## Position in the ecosystem

DR-DK SOVEREIGN AI OS owns the central governance and routing layer. This repository owns only its own records, references, snapshots, access boundary and verified evidence. Canonical product code and operational history remain in their designated repositories.

## This repository owns

- Continuity, protected memory references and recovery guidance.
- Its own metadata, indexes, policies and repository-specific evidence.
- Traceable source references and preservation notes.

## This repository does not own

- The canonical source code or release history of other repositories.
- Credentials or plaintext recovery secrets.
- The final decision to publish, deploy, restore or delete material.

## Safe handling flow

~~~text
Intake or snapshot → source/provenance check → owner review
→ classification → approved storage or named repository promotion
→ integrity verification → dated evidence record
~~~

Any promotion to another repository requires an explicit owner-approved target and scope. No bulk copying or cross-repository writes are implied.
