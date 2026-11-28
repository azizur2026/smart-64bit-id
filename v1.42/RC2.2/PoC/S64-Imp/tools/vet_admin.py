import argparse, json, os, sys, datetime
import psycopg2

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
VET = os.path.join(ROOT, "config", "virtual_engine_table.json")
HIST = os.path.join(ROOT, "config", "virtual_engine_history.json")
DSN = os.environ.get("S64_DSN", "")
STATES = ["STATE_UNALLOCATED","STATE_ACTIVE","STATE_QUARANTINED","STATE_DE_VERIFYING",
          "STATE_HE_SANITIZING","STATE_RECLAIM_COMMIT","STATE_EXHAUSTED","STATE_RETIRED_PERMANENT"]
ALLOWED = {
    "STATE_ACTIVE": {"STATE_QUARANTINED","STATE_EXHAUSTED","STATE_RETIRED_PERMANENT"},
    "STATE_QUARANTINED": {"STATE_DE_VERIFYING"},
    "STATE_DE_VERIFYING": {"STATE_HE_SANITIZING"},
    "STATE_HE_SANITIZING": {"STATE_RECLAIM_COMMIT"},
    "STATE_RECLAIM_COMMIT": {"STATE_ACTIVE"},
    "STATE_EXHAUSTED": {"STATE_RETIRED_PERMANENT"},
    "STATE_UNALLOCATED": {"STATE_ACTIVE"},
    "STATE_RETIRED_PERMANENT": set(),
}

def db():
    return psycopg2.connect(DSN)

def now():
    return datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

def log_event(veid, event, frm, to, reason, epoch=None):
    d = {"events": []}
    if os.path.exists(HIST):
        d = json.load(open(HIST))
    e = {"timestamp": now(), "virtual_engine_id": veid, "event": event,
         "previous_state": frm, "new_state": to, "reason": reason}
    if epoch is not None:
        e["generation_epoch"] = epoch
    d.setdefault("events", []).append(e)
    json.dump(d, open(HIST, "w"), indent=2)

def export():
    cx = db(); rows = []
    with cx.cursor() as c:
        c.execute("SELECT class_id, engine_no, physical_id, generation_epoch,"
                  " lifecycle_state, lineage FROM s64.virtual_engines ORDER BY 1,2")
        for cls, eng, phys, ep, st, lin in c.fetchall():
            rows.append({
                "virtual_engine_id": (cls << 21) | eng,
                "engine_identifier": phys,
                "lifecycle_state": st,
                "generation_epoch": ep,
                "lineage": lin,
                "class": format(cls, "04b"),
                "engine_name": "S64 Engine %s" % ("A" if eng == 42 else "B"),
                "location": "United Kingdom" if eng == 42 else "United States",
                "registered_at": "2026-11-27T00:00:00Z",
                "last_updated": now(),
                "remarks": "PoC",
            })
    cx.close()
    json.dump({"table_version": "2.0.0", "virtual_engine_table": rows},
              open(VET, "w"), indent=2)

def transition(eng, to, reason, qdh=False):
    if to not in STATES:
        sys.exit("unknown state %s" % to)
    cx = db()
    with cx.cursor() as c:
        c.execute("SELECT class_id, lifecycle_state, generation_epoch, lineage"
                  " FROM s64.virtual_engines WHERE engine_no=%s FOR UPDATE", (eng,))
        r = c.fetchone()
        if not r:
            sys.exit("engine %s not registered" % eng)
        cls, cur, epoch, lineage = r
        if to == "STATE_ACTIVE" and cur == "STATE_RETIRED_PERMANENT":
            sys.exit("REFUSED: RETIRED_PERMANENT is final outside QDH")
        if to not in ALLOWED.get(cur, set()):
            sys.exit("REFUSED: %s -> %s not permitted" % (cur, to))
        if cur == "STATE_RECLAIM_COMMIT" and to == "STATE_ACTIVE":
            epoch += 1
            lineage = list(lineage) + [{"epoch": epoch - 1, "profile": "v1.42",
                                        "reason": "QDH_SIM_RECLAIM"}]
        c.execute("UPDATE s64.virtual_engines SET lifecycle_state=%s,"
                  " generation_epoch=%s, lineage=%s WHERE class_id=%s AND engine_no=%s",
                  (to, epoch, json.dumps(lineage), cls, eng))
    cx.commit(); cx.close()
    log_event((cls << 21) | eng, "state_changed", cur, to, reason, epoch)
    export()
    print("%s -> %s (epoch %d)" % (cur, to, epoch))

def qdh(eng, reason):
    for step in ["STATE_DE_VERIFYING", "STATE_HE_SANITIZING",
                 "STATE_RECLAIM_COMMIT", "STATE_ACTIVE"]:
        transition(eng, step, reason, qdh=True)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("list")
    s = sp.add_parser("set-state"); s.add_argument("--engine", type=int, required=True)
    s.add_argument("--state", required=True); s.add_argument("--reason", default="")
    s = sp.add_parser("qdh"); s.add_argument("--engine", type=int, required=True)
    s.add_argument("--reason", default="QDH_SIM")
    s = sp.add_parser("export")
    a = ap.parse_args()
    if a.cmd == "list":
        export()
        for r in json.load(open(VET))["virtual_engine_table"]:
            print(r["virtual_engine_id"], r["class"], r["engine_identifier"],
                  r["lifecycle_state"], "epoch=%d" % r["generation_epoch"])
    elif a.cmd == "set-state":
        transition(a.engine, a.state, a.reason)
    elif a.cmd == "qdh":
        qdh(a.engine, a.reason)
    else:
        export(); print("exported")
