# S64 → Engine B → Dolibarr — CRU Integration Report

Date: 2026-11-28 (UTC+06:00)
Path: S64 CLI → Controller (C++) → VET → Engine B adapter → Dolibarr REST

## Preconditions

| # | Precondition | Status |
|---|---|---|
| 1 | S64 CLI available | PASS |
| 2 | Controller running | PASS |
| 3 | Engine B service running | PASS |
| 4 | Engine B mapped in VET | PASS — VEID 2097195, CLASS_0001/ENGINE_43 |
| 5 | Dolibarr API credentials | PASS — S64-Imp/.env (key exposed in chat: ROTATE) |
| 6 | Class/Engine routing | PASS — class=1 engine=43 state=2 |
| 7 | Contact ID 1 preserved | PASS — read-only access |
| 8 | No destructive operation | PASS — no delete |

## Test record

New contact created through the S64 CLI:
- firstname: S64
- lastname: Engine B CLI Test
- email: s64.engb.cli.20261128@example.com
- poste: PoC Engineer → updated to Senior PoC Engineer
- Dolibarr id: 2

## Matrix

| Test | Interface | Expected | Actual | Result |
|---|---|---|---|---|
| Create | S64 CLI | Contact created | id=2 | PASS |
| Read | S64 CLI | Correct record | fields match | PASS |
| Update | S64 CLI | Field modified | poste changed | PASS |
| Read after Update | S64 CLI | Updated field returned | Senior PoC Engineer | PASS |
| Persistence check | Dolibarr API GET | Data matches | matches | PASS |

## Evidence files
- engine_b_requests.log — Engine B POST/GET 200 responses
- cli_routing.log — Controller routing lines for engine=43
- read_after_update.txt — CLI read after update

## Disclosures

1. Source changes were made during this phase (Engine B contact adapter and
   three CLI verbs). This deviates from "no source changes during testing";
   the interface had to exist before CRU could be exercised through it.
2. No explicit duplicate check was performed before Create; uniqueness relied
   on a unique email.
3. Credentials: the Dolibarr API key appeared in a terminal transcript during this work
   (historical disclosure). The owner reports the key has been rotated; this report does not
   independently verify the current credential state.
4. The host CLI cannot resolve docker service names; all CRU CLI calls were
   executed inside the compose network (option A).
5. Contact is not bound to an S64 identity; this tests application-record CRU
   routed through S64, not identity allocation.
6. Delete and retirement were not tested.

## Verdict

PASS — CRU executed through the S64 interface, routing observed at
Controller and Engine B, persistence independently confirmed in Dolibarr,
subject to the disclosures above.
