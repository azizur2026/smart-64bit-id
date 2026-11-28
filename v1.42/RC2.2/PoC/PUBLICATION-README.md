# SMART 64-Bit ID (S64) v1.42 RC2.2 — Proof of Concept

**Filename:** `PUBLICATION-README.md`\
**Created on:** 2026-11-28\
**Last modified:** 2026-11-28\
**SMART 64-Bit ID Version & Revision:** v1.42 — Version 0, Revision 0010\
**Status:** Release Candidate 2.2 (RC2.2)\
**License:** AGPL-3.0\
**Email:** [contact@samara.com.bd](mailto:contact@samara.com.bd)

---

## Purpose

This directory contains implementation artifacts for the SMART 64-Bit ID (S64) v1.42 RC2.2 Version 0 Rev 0010 subset proof of concept (PoC).

The PoC demonstrates selected integration workflows. It is an implementation demonstration, not a complete implementation of the specification.

**No S64 conformance, production-readiness, or security-certification claim is made.**

## Deliverables

| File or directory         | Description                                                                                                                 |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `S64-Imp/`                | Clean, browsable S64 implementation PoC, including source code, tests, configuration, evidence, logs, SQL and documentation |
| `s64-dolibarr-review.tgz` | Dolibarr deployment Compose material                                                                                        |
| `dolibarr-schema.sql`     | Separate Dolibarr schema dump                                                                                               |

The Dolibarr schema dump is supplied separately; it is not contained in `s64-dolibarr-review.tgz`.

The original implementation review archive is retained locally under `QUARANTINE/` and is not part of this publication deliverable. The clean `S64-Imp/` directory is the implementation source for this release candidate.

## PoC scope

The PoC demonstrates selected workflows involving:

- A C++17 core/controller library (`libs64.so`) and CLI.
- A Python 3.8 ctypes client.
- Odoo and Dolibarr application integrations.
- A central PostgreSQL database for allocation and lifecycle state.
- Virtual Engine routing and lifecycle checks.
- Allocation reservation, dispatch, confirmation, and cancellation handling.
- A Dolibarr contact-to-S64 identity binding.
- Single-host, multiprocess CLI allocation smoke testing.

The tested Engine A and Engine B instances use separate integration paths. The PoC uses a single-host deployment and simulated UK/US geography; it does not demonstrate a geographically distributed deployment.

## Build and test note

Prebuilt native binaries and generated Python bytecode are not included in the publication tree. They are retained separately under `QUARANTINE/prebuilt-artifacts/`.

Reviewers should build the native components from the retained source code and follow the build and test instructions in `S64-Imp/README.md` and `S64-Imp/docs/DEPLOYMENT.md` before running the Python integration suites.

## Known limitations

The PoC does not demonstrate full specification conformance or production operation. In particular, the following remain outside the demonstrated scope:

- Multi-host distributed allocation and coordination.
- Full QDH recovery and tombstone-based non-reuse.
- Rollover handling.
- Allocator leases and distributed concurrency control.
- Complete history-chain integrity.
- Allocation idempotency.
- Automatic recovery of pending allocations.
- Cross-system atomic transactions.
- Elimination of the documented lifecycle-transition versus reservation race.

The concurrency smoke test covers the tested single-host multiprocess CLI scenario only. It must not be interpreted as evidence of multi-host concurrency or distributed-system safety.

## Verification

The following SHA-256 digests were checked against the retained Dolibarr deliverables:

| File                      | SHA-256                                                            |
| ------------------------- | ------------------------------------------------------------------ |
| `s64-dolibarr-review.tgz` | `5e348a7e843ba9cc8257c6cca1cc22ae962b2b50e360ed802a6c6185a9194188` |
| `dolibarr-schema.sql`     | `a0091ccb85163eb988f67d6f48ff9195f3af6d08cbd52502958788f32a123177` |

To verify these files from this directory:

```
echo '5e348a7e843ba9cc8257c6cca1cc22ae962b2b50e360ed802a6c6185a9194188  s64-dolibarr-review.tgz' | sha256sum -c -
echo 'a0091ccb85163eb988f67d6f48ff9195f3af6d08cbd52502958788f32a123177  dolibarr-schema.sql' | sha256sum -c -
```

## Relationship to the specification

The normative specification and related materials remain in the repository root. This PoC is an implementation artifact intended to illustrate selected integration workflows; it does not amend, replace, or override the specification.
