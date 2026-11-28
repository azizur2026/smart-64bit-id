
## Dolibarr binding (2026-11-28)

| File | Contents |
|---|---|
| `dolibarr/engine_b_requests.log` | Engine B POST/GET 200 responses |
| `dolibarr/cli_routing.log` | Controller routing lines (engine=43) |
| `dolibarr/read_after_update.txt` | CLI read-back after update |

Narrative: `../EVIDENCE-DOLIBARR-BINDING.md`
Caveat: the `s64_id` extrafield was created by SQL (`sql/dolibarr/002_extrafield_bootstrap.sql`), not the UI.

## Integrity increment (2026-11-28)
- `../EVIDENCE-INTEGRITY.md` — E007, watermark, reserve/dispatch/confirm, 12/12.
