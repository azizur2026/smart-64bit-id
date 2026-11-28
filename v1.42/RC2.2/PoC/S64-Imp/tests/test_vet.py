import os, sys, json, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from s64client import Lib, Store, S64Service

BASE = json.load(open(os.path.join(os.path.dirname(__file__), "..", "config", "virtual_engine_table.json")))
ok = bad = 0
def chk(l, c, x=""):
    global ok, bad
    if c: ok += 1; print("PASS %-26s %s" % (l, x))
    else: bad += 1; print("FAIL %-26s %s" % (l, x))

def svc_with(t):
    fd, p = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w") as f: json.dump(t, f)
    return S64Service(Lib(), Store(), vet_path=p)

def clone(): return json.loads(json.dumps(BASE))

t = clone(); t["virtual_engine_table"][1]["virtual_engine_id"] = t["virtual_engine_table"][0]["virtual_engine_id"]
try: svc_with(t); chk("dup VEID rejected", False)
except ValueError: chk("dup VEID rejected", True)

t = clone(); t["virtual_engine_table"][0]["class"] = "0010"
try: svc_with(t); chk("class/VEID mismatch", False)
except ValueError: chk("class/VEID mismatch", True)

t = clone(); t["virtual_engine_table"][1]["lifecycle_state"] = "BOGUS"
chk("invalid state -> 1004", svc_with(t).lib.route(1, 43)[0] == 1004)
t = clone(); t["virtual_engine_table"][1]["lifecycle_state"] = "STATE_RETIRED_PERMANENT"
chk("retired -> 1002", svc_with(t).lib.route(1, 43)[0] == 1002)
t = clone(); t["virtual_engine_table"][1]["lifecycle_state"] = "STATE_QUARANTINED"
chk("quarantined -> 1001", svc_with(t).lib.route(1, 43)[0] == 1001)

s = svc_with(BASE)
chk("missing VEID -> E013", s.lib.route(1, 44)[0] == 13)
a = svc_with(BASE).lib.route(1, 42); chk("route A", a[0] == 0, a[1])
b = svc_with(BASE).lib.route(1, 43); chk("route B", b[0] == 0, b[1])
print("%d passed, %d failed" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
