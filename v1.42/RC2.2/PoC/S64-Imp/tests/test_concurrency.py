import os, sys, subprocess, time, re
from concurrent.futures import ThreadPoolExecutor
import psycopg2

CLI = [sys.executable, "/opt/s64/cli/s64", "-L1", "--log-file", "/tmp/s64_concurrency.log"]
DSN = os.environ["S64_DSN"]
N, W = 8, 4
ok = True

def chk(label, cond, x=""):
    global ok
    print(("PASS " if cond else "FAIL ") + label + (" " + str(x) if x else ""))
    ok = ok and bool(cond)

def snap():
    with psycopg2.connect(DSN) as cx, cx.cursor() as cur:
        cur.execute("SELECT next_local FROM s64.allocation_seq WHERE class_id=1 AND engine_no=43")
        seq = cur.fetchone()[0]
        cur.execute("SELECT local_watermark FROM s64.virtual_engines WHERE class_id=1 AND engine_no=43")
        wm = cur.fetchone()[0]
        cur.execute("SELECT count(*) FROM s64.class_property WHERE state='pending'")
        pend = cur.fetchone()[0]
        cur.execute("SELECT count(*) FROM s64.class_property WHERE class_id=1 AND engine_no=43 AND state<>'pending'")
        act = cur.fetchone()[0]
    return seq, wm, pend, act

def alloc(i):
    t0 = time.time()
    p = subprocess.run(CLI + ["allocate", "--class=1", "--engine=43"],
                       capture_output=True, text=True)
    dt = time.time() - t0
    out = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
    return {"i": i, "rc": p.returncode, "out": out,
            "err": p.stderr.strip()[-160:], "dt": dt,
            "cmd": " ".join(CLI + ["allocate", "--class=1", "--engine=43"])}

seq0, wm0, pend0, act0 = snap()
print("before: seq=%d wm=%d pending=%d active=%d" % (seq0, wm0, pend0, act0))

t0 = time.time()
with ThreadPoolExecutor(max_workers=W) as ex:
    results = list(ex.map(alloc, range(N)))
wall = time.time() - t0

for r in results:
    print("req %d rc=%d id=%s %.2fs %s" % (r["i"], r["rc"], r["out"] or "-", r["dt"],
                                          ("stderr:" + r["err"]) if r["err"] else ""))

ids = [r["out"] for r in results if r["rc"] == 0]
chk("all subprocesses exited 0", all(r["rc"] == 0 for r in results), [r["rc"] for r in results])
chk("8 identities returned", len(ids) == N, len(ids))
chk("identities unique", len(set(ids)) == len(ids), len(set(ids)))
chk("identities well-formed",
    all(len(i) == 16 and i.startswith("140400056") and re.fullmatch(r"[0-9A-F]{16}", i) for i in ids))

seq1, wm1, pend1, act1 = snap()
print("after: seq=%d wm=%d pending=%d active=%d wall=%.2fs" % (seq1, wm1, pend1, act1, wall))
chk("seq advanced by exactly 8", seq1 - seq0 == N, seq1 - seq0)
chk("watermark mirrors sequence", seq1 == wm1, (seq1, wm1))
chk("no pending residue", pend1 == pend0, (pend0, pend1))
chk("active rows +8", act1 - act0 == N, act1 - act0)

with psycopg2.connect(DSN) as cx, cx.cursor() as cur:
    cur.execute("SELECT hex FROM s64.class_property WHERE class_id=1 AND engine_no=43 "
                "AND state<>'pending' AND btrim(hex) = ANY(%s)", (ids,))
    central = {r[0].strip() for r in cur.fetchall()}
    cur.execute("SELECT hex FROM engine_b.identity_records WHERE btrim(hex) = ANY(%s)", (ids,))
    eng = {r[0].strip() for r in cur.fetchall()}
chk("all present centrally", central == set(ids), len(central))
chk("all present in engine_b", eng == set(ids), len(eng))

print("NOTE: CLI has no idempotency key; a retried failed call would allocate a new identity.")
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
