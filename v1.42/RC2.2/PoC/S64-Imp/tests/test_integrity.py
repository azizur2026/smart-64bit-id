import os, sys, json, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
import psycopg2
from s64client import Lib, Store, S64Service

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DSN = os.environ["S64_DSN"]
ok = bad = 0
def chk(l, c, x=""):
    global ok, bad
    if c: ok += 1; print("PASS %-34s %s" % (l, x))
    else: bad += 1; print("FAIL %-34s %s" % (l, x))
def q1(sql, args=None):
    with psycopg2.connect(DSN) as cx, cx.cursor() as cur:
        cur.execute(sql, args or ()); return cur.fetchone()
def ex(sql, args=None):
    with psycopg2.connect(DSN) as cx, cx.cursor() as cur:
        cur.execute(sql, args or ())

HX = "1404000560000002"
svc = S64Service(Lib(), Store())

chk("valid class accepted", svc.validate(HX) == 0, HX)
ex("UPDATE s64.class_property SET class_id=2 WHERE hex=%s", (HX,))
chk("E007 class mismatch", svc.validate(HX) == 7)
ex("UPDATE s64.class_property SET class_id=1 WHERE hex=%s", (HX,))
chk("class restored", svc.validate(HX) == 0)

code, newhx = svc.allocate(1, 43)
chk("allocate ok", code == 0, "code=%s hx=%s" % (code, newhx))

row = q1("SELECT a.next_local, v.local_watermark FROM s64.allocation_seq a "
         "JOIN s64.virtual_engines v ON a.class_id=v.class_id AND a.engine_no=v.engine_no "
         "WHERE a.engine_no=43")
chk("watermark mirrors sequence", row[0] == row[1], "seq=%s wm=%s" % row)

cx = psycopg2.connect(DSN)
try:
    with cx.cursor() as cur:
        cur.execute("UPDATE s64.allocation_seq SET next_local=next_local+1 WHERE engine_no=43")
finally:
    cx.rollback(); cx.close()
row = q1("SELECT a.next_local, v.local_watermark FROM s64.allocation_seq a "
         "JOIN s64.virtual_engines v ON a.class_id=v.class_id AND a.engine_no=v.engine_no "
         "WHERE a.engine_no=43")
chk("rollback keeps both consistent", row[0] == row[1], "seq=%s wm=%s" % row)

ex("UPDATE s64.virtual_engines SET local_watermark=local_watermark+1 WHERE engine_no=43")
svc_d = S64Service(Lib(), Store())
chk("drift detected", bool(svc_d.drift))
code_d, _ = svc_d.allocate(1, 43)
chk("drift fails closed", code_d == 1008, "code=%s" % code_d)
ex("UPDATE s64.virtual_engines SET local_watermark="
   "(SELECT next_local FROM s64.allocation_seq WHERE engine_no=43) WHERE engine_no=43")

svc_s = S64Service(Lib(), Store())
ex("UPDATE s64.virtual_engines SET generation_epoch=generation_epoch+1 WHERE engine_no=43")
code_s, _ = svc_s.allocate(1, 43)
chk("stale epoch rejected", code_s == 19, "code=%s" % code_s)
ex("UPDATE s64.virtual_engines SET generation_epoch=generation_epoch-1 WHERE engine_no=43")

pend = lambda: q1("SELECT count(*) FROM s64.class_property WHERE state='pending'")[0]
before = pend()
vet = json.load(open(os.path.join(ROOT, "config", "virtual_engine_table.json")))
for r in vet["virtual_engine_table"]:
    if r["engine_identifier"].startswith("engine-b"):
        r["engine_identifier"] = "engine-b:9999"
fd, tmp = tempfile.mkstemp(suffix=".json")
with os.fdopen(fd, "w") as f: json.dump(vet, f)
code_f, _ = S64Service(Lib(), Store(), vet_path=tmp).allocate(1, 43)
chk("engine failure -> E021", code_f == 21, "code=%s" % code_f)
chk("no residue after cancellation", pend() == before, "pending=%s" % pend())

chk("duplicate insert refused", svc.insert(HX) == 9)

print("%d passed, %d failed" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
