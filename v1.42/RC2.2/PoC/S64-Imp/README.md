# SMART 64Bit ID — Integration PoC

Proves that heterogeneous applications can share one S64 identity infrastructure without
replacing either application: Odoo 19 (Python/PostgreSQL) and Dolibarr (PHP/MariaDB)
each keep their own GUI, database and records, while a C++ Controller resolves a
Virtual Engine from a 25-bit Virtual Engine ID and dispatches to the right engine.

Implements a **subset** of S64 v1.42 RC2.2. It is not a conforming implementation and
makes no production claims.

## Verified status

| Area | Result |
|---|---|
| Native bit layout / vectors | 30/30 |
| Error-code negatives | 14/14 |
| Lifecycle (8 states) | 10/10 |
| VET routing | 8/8 |
| Lifecycle admin / history | 5/5 |
| Integrity (E007, watermark, epoch, reserve) | 12/12 |
| Concurrency (8 requests, 4 workers) | PASS |
| Odoo GUI ↔ CLI consistency | PASS |
| Dolibarr CLI CRU → Engine B | PASS |
| Dolibarr identity binding (display) | PASS |

## Layout

    native/   C++17 core, Controller, error registry, logger, C ABI → build/libs64.so
    python/   s64client.py (ctypes wrapper, store, service)
    cli/      s64 — standalone CLI (runs inside the compose network)
    addons/   s64_odoo — Odoo 19 addon
    engine/   engine_service.py — Engine A/B HTTP services
    config/   virtual_engine_table.json (generated), history
    sql/      001_schema.sql (schema), 002_seed.sql (engines+sequence),
              900_reset.sql (DESTRUCTIVE, PoC reset only), dolibarr/002_extrafield_bootstrap.sql
    tools/    vet_admin.py — lifecycle transitions + history + export
    tests/    native, negative, lifecycle, vet, admin, integrity, concurrency
    docs/     ARCHITECTURE, DEPLOYMENT, LIMITATIONS, EVIDENCE-*

## Quick start

    docker compose up -d
    ./cli/s64 -L3 allocate --class=1 --engine=43     # run inside network, see DEPLOYMENT

## Documentation

- `docs/ARCHITECTURE.md` — components, data flow, storage model
- `docs/DEPLOYMENT.md` — reproducible setup from zero
- `docs/LIMITATIONS.md` — everything deliberately not implemented
- `docs/EVIDENCE-*.md` — executed test evidence

## Claims

Selected v1.42 behaviours are demonstrated. Retirement safety, QDH recovery, permanent
non-reuse and production readiness are **not** claimed.
