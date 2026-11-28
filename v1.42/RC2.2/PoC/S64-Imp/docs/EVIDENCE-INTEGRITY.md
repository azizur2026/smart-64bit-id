# Lifecycle Guard & Registry Integrity — Implementation Report

Date: 2026-11-28 · Scope: E007, transactional watermark, reserve/dispatch/confirm

## Files changed

| File | Change |
|---|---|
| python/s64client.py | E007 compare; find() returns state; tx_next/reserve/confirm/cancel/watermark_drift; record_central epoch-conditional + state='active'; allocate rewritten; drift flag at init; CTRL-1007/1008 |
| addons/s64_odoo/s64client.py | mirror |
| tests/test_integrity.py | new (12 checks) |
| DB | local_watermark initialised to allocation_seq |

Unchanged: native/, vet_admin.py, VET JSON, lifecycle transitions.

## Test commands (executed)

    docker compose exec -T engine-b python3 /opt/s64/tests/test_integrity.py
    python3 tests/test_negative.py
    python3 tests/test_vet.py
    python3 tests/test_admin.py
    docker compose exec -T engine-b python3 /opt/s64/tests/test_lifecycle.py
    cd native && ./build/s64_tests

## Results

| Suite | Result |
|---|---|
| Integrity (new) | 12/12 |
| Negatives | 14/14 |
| VET | 8/8 |
| Admin | 5/5 |
| Lifecycle | 10/10 |
| Native | 30/30 |

Key results: valid class OK; mismatch E007; watermark mirrors sequence; rollback consistent;
drift detected and fail-closed (CTRL-1008); stale epoch rejected (E019); engine failure E021
with no residue; duplicate insert E009.

## E006 / E012 (documented, not exercised)

- **E006 CLASS_RECORD_MISSING** requires a separate allocation registry whose Class record is
  absent. In this design `class_property` is both records in one row, so the condition is
  unrepresentable; it surfaces as E008. Not fabricated.
- **E012 VALIDATION_UNAVAILABLE** requires an authoritative query that cannot complete. Any
  such condition fails at connection level before the Controller, so it cannot be triggered
  without fake failure injection. Documented as unexercised.

## Limitations

- Reserve/confirm reduces but does not eliminate partial failure: a crash after reserve leaves
  a `pending` row (visible, not resolvable). No automatic recovery.
- A failed cancellation is reported as CTRL-1007, never as clean.
- No cross-system atomicity claimed.
- Tombstones, non-reuse, E016/E018 remain out of scope.
- The host cannot resolve container names; network-dependent tests must run inside compose.

## Verdict

PASS — approved scope implemented and verified; limitations above.

## Concurrency test (added before closure)

Standalone, subprocess-driven through the real `cli/s64` executable.
8 allocation requests, worker pool of 4, same Engine B (43), run inside the compose network.

Command:

    docker compose exec -T engine-b python3 /opt/s64/tests/test_concurrency.py

Result: PASS

    before: seq=7  wm=7  pending=0 active=4
    req 0..7 → 8 distinct identities, rc=0, 0.24–0.34s each
    after:  seq=15 wm=15 pending=0 active=12 wall=0.61s

    unique identities ......... PASS
    seq advanced by exactly 8 . PASS
    watermark mirrors sequence  PASS (15,15)
    no pending residue ........ PASS
    active rows +8 ............ PASS
    present centrally ......... PASS (8)
    present in engine_b ....... PASS (8)

Interpretation: allocation is serialized by the `allocation_seq` row lock; no duplicate
Local, no lost update, no orphan. Scope of proof: single-host, multi-process CLI allocation. The Engine `HTTPServer`
serialises requests, so Engine-side concurrency is not established. Allocation racing a
lifecycle/epoch transition is not tested (epoch subqueries are unlocked — see LIMITATIONS).

Retry/idempotency: the CLI has no idempotency key. A retried failed call allocates a new
identity. Unsupported by design; not added.
