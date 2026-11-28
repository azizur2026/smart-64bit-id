# Controller-local codes (non-normative)

These are **not** S64 specification errors. They are produced by the Controller only.

| Code | Meaning | Behaviour |
|---|---|---|
| CTRL-1001 | Engine not available (quarantine states, unallocated) | refuse |
| CTRL-1002 | Engine `STATE_RETIRED_PERMANENT` | refuse |
| CTRL-1003 | Engine ambiguous for Class | refuse |
| CTRL-1004 | Invalid / unknown lifecycle_state | refuse |
| CTRL-1005 | `STATE_EXHAUSTED` | readable, not allocatable |
| CTRL-1006 | Binding conflict (contact or identity already bound) | refuse |
| CTRL-1007 | Allocation residue (cancellation failed) | error, not clean |
| CTRL-1008 | Sequence/watermark drift | fail closed |

Tests assert both the code and the absence of an unsafe allocation.
