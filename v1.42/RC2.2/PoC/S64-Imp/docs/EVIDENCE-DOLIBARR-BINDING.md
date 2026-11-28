# S64 → Dolibarr Identity Binding — Implementation Report

Date: 2026-11-28 (UTC+06:00)
Scope: approved minimum increment (display-only GUI, s64_id only, no new CLI command)

## 1. Files changed

| File | Change |
|---|---|
| python/s64client.py | Store.add_binding/binding_of_contact/binding_of_hex; S64Service.bind_identity; CTRL-1006 name |
| addons/s64_odoo/s64client.py | re-copied vendored mirror |
| cli/s64 | update-contact gains --s64-id; read-contact returns s64_id |
| DB s64 | new table app_binding (PK app+contact_id, UNIQUE hex) |
| Dolibarr DB | llx_extrafields row + llx_socpeople_extrafields.s64_id column |
| engine/engine_service.py | UNCHANGED (approved: no adapter change needed) |

## 2. CLI commands used

    update-contact --engine=43 --id=2 --s64-id=1404000560000002
    read-contact   --engine=43 --id=2

## 3. Identity and routing

- Identity: 1404000560000002
- VEID: 2097195 (class 0001 << 21 | engine 43)
- Route: class=1 engine=43 state=2 -> engine-b:9102

## 4. Contact

- Dolibarr contact id 2, "S64 Engine B CLI Test", s64.engb.cli.20261128@example.com
- Contact id 1 untouched.

## 5. CLI read-back

    {"id":"2", ..., "poste":"Senior PoC Engineer", "s64_id":"1404000560000002"}

## 6. Dolibarr GUI

Contact card shows: S64 ID = 1404000560000002 (verified visually).

## 7. API persistence

    {'options_s64_id': '1404000560000002'}

## 8. Duplicate binding

Second attempt with same contact/identity:

    CTRL-1006 BINDING_CONFLICT

## 9. Test matrix

| Test | Result |
|---|---|
| Allocate identity (Engine B) | PASS |
| Bind contact 2 | PASS |
| CLI read-back | PASS |
| GUI visibility | PASS |
| API persistence | PASS |
| Duplicate bind refused (same identity) | PASS — CTRL-1006 |
| Contact already bound (different identity) | PASS — CTRL-1006 |

## 10. Limitations

- Checks are sequential (read → check → write). DB constraints (PK contact,
  UNIQUE hex) make the final commit safe, but a failure between the Dolibarr
  write and the binding insert could orphan a value. Not concurrency-tested.
- Binding is display-only; Dolibarr cannot allocate or validate.
- No unbind path; no retirement propagation.
- Extrafield created via SQL (UI path unavailable) — documented deviation.
- No git commit for this increment.


## 10a. Dolibarr extrafield bootstrap (approved deviation)

Not configured through the Dolibarr UI. Applied directly as `sql/dolibarr/002_extrafield_bootstrap.sql`.
Assumptions: prefix `llx_`, entity 1, `elementtype='socpeople'`, image `dolibarr/dolibarr:latest`,
MariaDB 11.4. The script is **not idempotent**.

## 10b. s64.app_binding — schema and constraints

    app varchar(16) DEFAULT 'dolibarr' | contact_id bigint | class_id smallint
    engine_no integer | hex char(16) UNIQUE | bound_at timestamptz
    PRIMARY KEY (app, contact_id)

- PK: one identity per application contact.
- UNIQUE(hex): one identity cannot be bound to two contacts (across apps).
- Application scoping: `app` column; current value only `dolibarr`.
- No foreign key to `s64.class_property` (PoC simplification).

## 10c. Write ordering and failure behaviour

1. read Dolibarr contact
2. local duplicate checks
3. PUT Dolibarr (array_options.options_s64_id)
4. INSERT s64.app_binding + commit

If step 3 fails → CTRL/E-code, no local row.
If step 4 fails **after** step 3 → Dolibarr holds the value, local table does not
(**orphan**). No rollback across databases; **no atomicity claimed**.

## Verdict

PASS for the approved increment, subject to limitations above.
