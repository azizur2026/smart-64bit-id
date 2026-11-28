# PoC Test Evidence

Recorded 2026-11-27 (UTC+06:00). Each result below was executed, not inferred.

## 1. Native core

    $ ./build/s64_tests
    30/30 checks passed

Covers: canonical class vectors, V-IN-01..09, V-PRO-01..05, V-FLD-01..06,
serialization (`1404000540000007`), shard key `0x20002A`, routing.

## 2. Negative tests (end-to-end)

    $ python3 tests/test_negative.py | tee logs/evidence_negatives.txt
    PASS IN-01        E011 MALFORMED_INPUT
    PASS IN-02        E011 MALFORMED_INPUT
    PASS IN-03        E011 MALFORMED_INPUT
    PASS IN-06b       E011 MALFORMED_INPUT
    PASS IN-07        E001 INVALID_LENGTH
    PASS PRO-01       E002 UNSUPPORTED_PROFILE
    PASS PRO-03       E002 UNSUPPORTED_PROFILE
    PASS FLD-01       E003 RESERVED_BITS_NONZERO
    PASS FLD-03       E004 CLASS_ZERO
    PASS FLD-04       E005 CLASS_RESERVED
    PASS FLD-06       E003 RESERVED_BITS_NONZERO
    PASS AUTH-E008    E008 ALLOCATION_NOT_FOUND
    PASS DUP-E009     E009 ALLOCATION_CONFLICT
    PASS ALLOC-E023   E023 COORDINATE_OUT_OF_RANGE
    14 passed, 0 failed

## 3. CLI operations

    $ ./cli/s64 -L1 allocate --class=1
    1404000540000000
    $ ./cli/s64 -L1 list --class=1
    1 42 0 1404000540000000
    1 42 1 1404000540000001
    1 42 2 1404000540000002
    $ ./cli/s64 -L3 validate --id=1404000540000002
    ... | INFO | validate | stages 1-3 ok
    ... | INFO | route    | class=1 engine=42 -> engine_a
    OK
    $ ./cli/s64 -L1 get --id=1404000540000002
    class=1 engine=42 local=2 profile=v1.42 role=1 state=valid

Local 0 was allocated successfully — confirms Local 0 is valid, not a sentinel.

## 4. GUI / CLI consistency (Test A)

| Direction | Action | Observed |
|---|---|---|
| GUI → store | Allocate in Odoo | `1404000540000002`, status `allocated` |
| GUI → store | Validate in Odoo | status `valid`; CLI reads `state=valid` |
| CLI → store | `set-state ... --state=reviewed` | `OK`; `get` shows `state=reviewed` |
| CLI → GUI | F5 contact, no clicks | form shows `reviewed` |

## 5. Class-aware dispatch (Test D)

    $ ./cli/s64 -L3 validate --id=1414000540000000
    ... | INFO | route | class=5 engine=42 -> engine_b
    OK
    $ ./cli/s64 -L1 get --id=1414000540000000
    class=5 engine=42 local=0 profile=v1.42 role=1 state=allocated

Same engine number (42) in two classes resolves to two different engines —
the 25-bit Virtual Engine ID is doing the sharding.

## 6. Timestamped logging

    $ tail logs/s64_20261127.log
    2026-11-27T01:40:25.881Z | INFO | validate | stages 1-3 ok
    2026-11-27T01:40:25.882Z | INFO | route    | class=1 engine=42 -> engine_a

    $ docker compose exec -T odoo tail -3 /var/lib/odoo/s64.log
    2026-11-27T06:09:00.090Z | INFO | validate | stages 1-3 ok
    2026-11-27T06:09:00.095Z | INFO | route    | class=1 engine=42 -> engine_a

GUI and CLI evidence share one format and one clock (UTC).

## Not tested / not implemented

Class immutability enforcement (E015 path), retirement/tombstones, E030 provenance,
E022/E029 rollover, QDH, multi-host concurrency, restart-during-allocation.
(Single-host, multi-process CLI allocation IS tested: 8 requests / 4 workers — see
EVIDENCE-INTEGRITY.md.)
