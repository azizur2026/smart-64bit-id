# Architecture

## Identity format (v1.42)

    63 Ver | 62-59 Rev | 58 Role | 57-54 Res | 53-50 Class | 49-29 Engine | 28-0 Local

Identity Core = Class + Engine + Local (54 bits). Virtual Engine ID = Class << 21 | Engine (25 bits).

## Components

    Odoo addon (Python) ─┐
                          ├─ s64client (ctypes) ─ libs64.so (C++)
    CLI (Python) ─────────┘                        Controller: validate, route, can_allocate
                                                     │ VEID → VET row
                                       ┌─────────────┴─────────────┐
                                       ▼                           ▼
                                  engine-a:9101                engine-b:9102
                                  (PostgreSQL schema)          (Dolibarr REST)

## Storage model

- Central S64 PostgreSQL: `class_property` (Class record + allocation + state),
  `allocation_seq` (authoritative counter), `virtual_engines` (lifecycle, epoch, watermark,
  lineage), `app_binding` (application ↔ identity), `tombstones` (unused).
- Engine A keeps its own `engine_a.identity_records`; Engine B holds no identity store and
  forwards to Dolibarr.
- Class is stored centrally with every identity and never derived from the engine.

## Request flow

1. Client validates stages 1–3 (format, profile, field) in C++.
2. Stage 4 checks authoritative state (existence, active, E007 class agreement).
3. Stage 5 resolves `(Class, Engine)` in the VET and checks lifecycle state.
4. Allocation: `tx_next` (row-locked sequence + watermark) → `reserve` (epoch-conditional,
   state=`pending`) → HTTP dispatch → `confirm` (`state='allocated'`) or `cancel`.
5. Reads ignore `pending` rows; administrative SQL can see them.

## Lifecycle

Eight normative states. Only `STATE_ACTIVE` allocates; `STATE_EXHAUSTED` remains readable;
quarantine states and `STATE_RETIRED_PERMANENT` are refused. `vet_admin.py` alone may
change state, appends history, and exports the VET JSON.

## Controller-local codes

`CTRL-1001` unavailable, `1002` retired, `1003` ambiguous engine, `1004` invalid state,
`1005` exhausted, `1006` binding conflict, `1007` residue pending, `1008` watermark drift.
These are **not** S64 specification codes.
