import os, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from s64client import Store, Lib, S64Service

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ADM = [sys.executable, os.path.join(ROOT, "tools", "vet_admin.py")]
ok = bad = 0
def chk(l, c, x=""):
    global ok, bad
    if c: ok += 1; print("PASS %-30s %s" % (l, x))
    else: bad += 1; print("FAIL %-30s %s" % (l, x))
def run(*a): return subprocess.run(ADM + list(a), capture_output=True, text=True)

st = Store()
def reset():
    cur = st.cx.cursor()
    cur.execute("UPDATE s64.virtual_engines SET lifecycle_state='STATE_ACTIVE',"
                " generation_epoch=1, lineage='[]'::jsonb WHERE engine_no=43")
    cur.execute("DELETE FROM s64.class_property WHERE engine_no=42 AND local_id IN (5000,5001)")
    st.cx.commit()
    subprocess.run(ADM + ["export"], capture_output=True)

try:
    reset()
    run("set-state", "--engine", "43", "--state", "STATE_RETIRED_PERMANENT", "--reason", "L4")
    r = run("set-state", "--engine", "43", "--state", "STATE_ACTIVE", "--reason", "L4-should-fail")
    chk("L4 retired->active refused", r.returncode != 0, r.stderr.strip()[:40])

    reset()
    run("set-state", "--engine", "43", "--state", "STATE_QUARANTINED", "--reason", "L5")
    chk("L5 history appended", "L5" in open(os.path.join(ROOT, "config", "virtual_engine_history.json")).read())

    svc = S64Service(Lib(), st)
    code, hx = svc.allocate(1, 43)
    chk("L5 no ID while quarantined", code == 1001 and hx is None, "code=%s" % code)

    ep = st.current_epoch(1, 42)
    chk("stale epoch rejected", st.record_central(1, 42, 5000, "1404000540001388", 1, "x:1", ep - 1) is False)
    chk("current epoch accepted", st.record_central(1, 42, 5001, "1404000540001389", 1, "x:1", ep) is True)
finally:
    reset()

print("%d passed, %d failed" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
