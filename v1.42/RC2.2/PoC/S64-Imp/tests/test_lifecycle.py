import os, sys, json, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from s64client import Lib, Store, S64Service

BASE = json.load(open(os.path.join(os.path.dirname(__file__), "..", "config", "virtual_engine_table.json")))
ok = bad = 0
def chk(l, c, x=""):
    global ok, bad
    if c: ok += 1; print("PASS %-26s %s" % (l, x))
    else: bad += 1; print("FAIL %-26s %s" % (l, x))

def svc(state):
    t = json.loads(json.dumps(BASE))
    t["virtual_engine_table"][1]["lifecycle_state"] = state
    fd, p = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w") as f: json.dump(t, f)
    return S64Service(Lib(), Store(), vet_path=p)

s = svc("STATE_QUARANTINED"); chk("quarantined: route blocked", s.lib.route(1,43)[0]==1001)
s = svc("STATE_QUARANTINED"); chk("quarantined: alloc blocked", s.lib.can_allocate(1,43)==1001)
s = svc("STATE_ACTIVE");      chk("active: route ok", s.lib.route(1,43)[0]==0)
s = svc("STATE_ACTIVE");      chk("active: alloc ok", s.lib.can_allocate(1,43)==0)
s = svc("STATE_RETIRED_PERMANENT"); chk("retired: route blocked", s.lib.route(1,43)[0]==1002)
s = svc("STATE_RETIRED_PERMANENT"); chk("retired: alloc blocked", s.lib.can_allocate(1,43)==1002)
s = svc("STATE_EXHAUSTED");   chk("exhausted: route ok", s.lib.route(1,43)[0]==0)
s = svc("STATE_EXHAUSTED");   chk("exhausted: alloc blocked", s.lib.can_allocate(1,43)==1005)
s = svc("BOGUS");             chk("invalid state blocked", s.lib.route(1,43)[0]==1004)
s = svc("STATE_ACTIVE");      chk("missing VEID", s.lib.route(1,44)[0]==13)
print("%d passed, %d failed" % (ok, bad))
sys.exit(0 if bad==0 else 1)
