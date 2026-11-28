# Limitations (consolidated)

## Not implemented at all
- QDH recovery: quarantine/DE/HE/epoch/attestation workflow is simulated only.
- Tombstones, permanent retirement, non-reuse enforcement (E016/E018).
- Rollover / exhaustion (E022/E029).
- No allocator leases or distributed lease coordination. Epoch-based conditional fencing is
  implemented and tested at the central database write boundary; this does not establish
  multi-host or distributed concurrency safety.
- History chains and partial unique index.
- Unbind; retirement propagation to applications.

## Implemented but unexercised
- `E006 CLASS_RECORD_MISSING` — unrepresentable while `class_property` is a single merged
  record; surfaces as `E008`.
- `E012 VALIDATION_UNAVAILABLE` — DB failures occur before the Controller.

## Structural simplifications
- Engines A/B are HTTP services and schemas on one host, not separate machines.
- Physical-node abstraction, node-wide quarantine, hardware address lifecycle: absent.
- VET JSON is a routing directory generated from PostgreSQL, not the normative control table.
- Class is served only as `0001` for both applications.

## Concurrency
- Epoch checks in `tx_next()` and `reserve()` are subqueries on `virtual_engines`; that row is
  **not locked**. A concurrent `vet_admin` transition can interleave between check and commit.
  Sequential stale-epoch rejection is tested; race-safety against a live transition is not.
- Engine service uses Python `HTTPServer`, which serialises requests. Engine-side concurrent
  handling is therefore not established by the concurrency test.

## Consistency
- No cross-database atomicity between Dolibarr and S64 PostgreSQL.
- Reserve/dispatch/confirm reduces but does not eliminate orphans; `pending` rows are
  visible, never auto-recovered.
- Binding uses read→check→write; DB constraints make commit safe, crash windows remain.

## Verified scope
- Concurrency claim is narrowly: single-host, multi-process CLI allocation under the tested
  conditions (8 requests, 4 workers). Not Engine-side concurrency, not lifecycle-transition
  races, not multi-host, not failover or replication.

## Claims
Selected v1.42 behaviours only. Not conformant, not production-ready, no security claims
beyond loopback binding and secrets kept out of source.
