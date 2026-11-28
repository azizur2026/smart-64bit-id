import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from s64client import Lib, Store, S64Service

lib = Lib(); lib.level(0)
svc = S64Service(lib, Store())
ok = bad = 0

def chk(label, got, exp):
    global ok, bad
    if got == exp:
        ok += 1; print("PASS %-12s E%03d %s" % (label, got, lib.name(got)))
    else:
        bad += 1; print("FAIL %-12s got E%03d want E%03d" % (label, got, exp))

cases = [
    ("IN-01",  "0x1404000540000001", 11),
    ("IN-02",  " 1404000540000001",  11),
    ("IN-03",  "140400054000000G",   11),
    ("IN-06b", "xyz",                11),
    ("IN-07",  "140400054000000",     1),
    ("PRO-01", "9404000540000001",    2),
    ("PRO-03", "0C00000540000001",    2),
    ("FLD-01", "1444000540000001",    3),
    ("FLD-03", "1400000540000001",    4),
    ("FLD-04", "1424000540000001",    5),
    ("FLD-06", "1464000540000001",    3),
]
for label, hx, exp in cases:
    chk(label, lib.validate(hx)[0], exp)

chk("AUTH-E008", svc.validate("1404000540000999"), 8)
chk("DUP-E009",  svc.insert("1404000540000002"),   9)
chk("ALLOC-E023", svc.allocate(1, 2097152)[0],     23)

print("%d passed, %d failed" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
