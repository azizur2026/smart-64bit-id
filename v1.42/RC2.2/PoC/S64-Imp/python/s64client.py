import ctypes, json, os, datetime, urllib.request, urllib.error, urllib.parse
from ctypes import (c_char_p, c_int, c_uint, c_ubyte, c_ulonglong,
                    POINTER, Structure, create_string_buffer, byref)
import psycopg2

HERE = os.path.dirname(os.path.abspath(__file__))
LIB_PATH = os.environ.get("S64_LIB", os.path.join(HERE, "..", "native", "build", "libs64.so"))
VET_PATH = os.environ.get("S64_VET", os.path.join(HERE, "..", "config", "virtual_engine_table.json"))
S64_PORT = os.environ.get("S64_PORT", "5432")
DSN_DEFAULT = os.environ.get("S64_DSN") or (
    "host=127.0.0.1 port=" + S64_PORT + " dbname=s64 user=odoo password=" +
    os.environ.get("POSTGRES_PASSWORD", ""))

class Fields(Structure):
    _fields_ = [("id", c_ulonglong), ("version", c_ubyte), ("revision", c_ubyte),
                ("role", c_ubyte), ("reserved", c_ubyte), ("cls", c_ubyte),
                ("engine", c_uint), ("local", c_uint)]

class Lib:
    def __init__(self, path=LIB_PATH):
        self.l = ctypes.CDLL(os.path.abspath(path)); L = self.l
        L.s64_validate_hex.argtypes = [c_char_p, POINTER(Fields), POINTER(c_int)]
        L.s64_validate_hex.restype = c_int
        L.s64_build_id.argtypes = [c_uint, c_uint, c_uint, c_uint]
        L.s64_build_id.restype = c_ulonglong
        L.s64_route.argtypes = [c_uint, c_uint, c_char_p, ctypes.c_size_t]
        L.s64_route.restype = c_int
        L.s64_add_engine_ex.argtypes = [c_uint, c_uint, c_char_p, c_int, c_int]
        L.s64_can_allocate.argtypes = [c_uint, c_uint]
        L.s64_can_allocate.restype = c_int
        L.s64_set_log_level.argtypes = [c_int]
        L.s64_set_log_file.argtypes = [c_char_p]
        L.s64_code_name.argtypes = [c_int]; L.s64_code_name.restype = c_char_p
    def level(self, n): self.l.s64_set_log_level(n)
    def logfile(self, p): self.l.s64_set_log_file(p.encode() if p else None)
    def validate(self, s):
        f, st = Fields(), c_int(-1)
        code = self.l.s64_validate_hex(s.encode(), byref(f), byref(st))
        return code, f, st.value
    def build(self, cls, eng, loc, role=1):
        return self.l.s64_build_id(cls, eng, loc, role)
    def route(self, cls, eng):
        buf = create_string_buffer(128)
        return self.l.s64_route(cls, eng, buf, 128), buf.value.decode()
    def add_engine(self, cls, eng, dest, status, ok=True):
        self.l.s64_add_engine_ex(cls, eng, dest.encode(), status, 1 if ok else 0)
    def can_allocate(self, cls, eng):
        return self.l.s64_can_allocate(cls, eng)
    def name(self, code):
        return {1001: "ENGINE_INACTIVE", 1002: "ENGINE_RETIRED", 1004: "ENGINE_STATUS_INVALID", 1005: "ENGINE_EXHAUSTED", 1006: "BINDING_CONFLICT", 1007: "RESIDUE_PENDING", 1008: "WATERMARK_DRIFT",
                1003: "ENGINE_AMBIGUOUS"}.get(code, self.l.s64_code_name(code).decode() if 0 <= code <= 31 else "CONTROLLER")

class Store:
    def __init__(self, dsn=DSN_DEFAULT):
        self.cx = psycopg2.connect(dsn)
    def find(self, hx):
        with self.cx.cursor() as c:
            c.execute("SELECT class_id, engine_no, local_id, profile, role, physical_id, state "
                      "FROM s64.class_property WHERE hex=%s", (hx,))
            return c.fetchone()
    def next_local(self, cls, eng):
        with self.cx.cursor() as c:
            c.execute("SELECT next_local FROM s64.allocation_seq "
                      "WHERE class_id=%s AND engine_no=%s FOR UPDATE", (cls, eng))
            row = c.fetchone()
            if not row: raise RuntimeError("no allocation_seq row for (%d,%d)" % (cls, eng))
            loc = row[0]
            while True:
                c.execute("SELECT 1 FROM s64.class_property WHERE class_id=%s "
                          "AND engine_no=%s AND local_id=%s", (cls, eng, loc))
                if not c.fetchone(): break
                loc += 1
            c.execute("UPDATE s64.allocation_seq SET next_local=%s "
                      "WHERE class_id=%s AND engine_no=%s", (loc + 1, cls, eng))
            return loc
    def record_central(self, cls, eng, loc, hx, role, dest, epoch):
        with self.cx.cursor() as c:
            c.execute("INSERT INTO s64.class_property"
                      "(class_id,engine_no,local_id,profile,role,physical_id,hex)"
                      " SELECT %s,%s,%s,'v1.42',%s,%s,%s"
                      " WHERE (SELECT generation_epoch FROM s64.virtual_engines"
                      "        WHERE class_id=%s AND engine_no=%s) = %s",
                      (cls, eng, loc, role, dest, hx, cls, eng, epoch))
            if c.rowcount == 0:
                self.cx.rollback(); return False
            c.execute("UPDATE s64.allocation_seq SET next_local=GREATEST(next_local,%s) "
                      "WHERE class_id=%s AND engine_no=%s", (loc + 1, cls, eng))
        self.cx.commit(); return True
    def current_epoch(self, cls, eng):
        with self.cx.cursor() as c:
            c.execute("SELECT generation_epoch FROM s64.virtual_engines"
                      " WHERE class_id=%s AND engine_no=%s", (cls, eng))
            r = c.fetchone()
            return r[0] if r else None
    def add_binding(self, contact_id, cls, eng, hx):
        with self.cx.cursor() as c:
            c.execute("INSERT INTO s64.app_binding(app,contact_id,class_id,engine_no,hex)"
                      " VALUES ('dolibarr',%s,%s,%s,%s)", (contact_id, cls, eng, hx))
        self.cx.commit()

    def binding_of_contact(self, contact_id):
        with self.cx.cursor() as c:
            c.execute("SELECT hex FROM s64.app_binding WHERE app='dolibarr' AND contact_id=%s",
                      (contact_id,))
            r = c.fetchone(); return r[0] if r else None

    def binding_of_hex(self, hx):
        with self.cx.cursor() as c:
            c.execute("SELECT contact_id FROM s64.app_binding WHERE hex=%s", (hx,))
            r = c.fetchone(); return r[0] if r else None

    def tx_next(self, cls, eng, epoch):
        with self.cx.cursor() as c:
            c.execute("UPDATE s64.allocation_seq SET next_local=next_local+1"
                      " WHERE class_id=%s AND engine_no=%s"
                      " AND (SELECT generation_epoch FROM s64.virtual_engines"
                      "      WHERE class_id=%s AND engine_no=%s)=%s"
                      " RETURNING next_local-1", (cls, eng, cls, eng, epoch))
            r = c.fetchone()
            if not r:
                self.cx.rollback(); return None
            loc = r[0]
            c.execute("UPDATE s64.virtual_engines SET local_watermark=%s"
                      " WHERE class_id=%s AND engine_no=%s", (loc + 1, cls, eng))
        return loc

    def reserve(self, cls, eng, loc, hx, role, dest, epoch):
        with self.cx.cursor() as c:
            c.execute("INSERT INTO s64.class_property"
                      "(class_id,engine_no,local_id,profile,role,physical_id,hex,state)"
                      " SELECT %s,%s,%s,'v1.42',%s,%s,%s,'pending'"
                      " WHERE (SELECT generation_epoch FROM s64.virtual_engines"
                      "        WHERE class_id=%s AND engine_no=%s)=%s",
                      (cls, eng, loc, role, dest, hx, cls, eng, epoch))
            if c.rowcount == 0:
                self.cx.rollback(); return False
        self.cx.commit(); return True

    def confirm(self, cls, eng, loc):
        with self.cx.cursor() as c:
            c.execute("UPDATE s64.class_property SET state='allocated'"
                      " WHERE class_id=%s AND engine_no=%s AND local_id=%s AND state='pending'",
                      (cls, eng, loc))
            n = c.rowcount
        self.cx.commit(); return n == 1

    def cancel(self, cls, eng, loc):
        try:
            with self.cx.cursor() as c:
                c.execute("DELETE FROM s64.class_property WHERE class_id=%s AND engine_no=%s"
                          " AND local_id=%s AND state='pending'", (cls, eng, loc))
            self.cx.commit(); return True
        except Exception:
            self.cx.rollback(); return False

    def watermark_drift(self):
        with self.cx.cursor() as c:
            c.execute("SELECT a.class_id, a.engine_no, a.next_local, v.local_watermark"
                      " FROM s64.allocation_seq a JOIN s64.virtual_engines v"
                      " ON a.class_id=v.class_id AND a.engine_no=v.engine_no")
            return [r for r in c.fetchall() if r[2] != r[3]]

    def state_of(self, hx):
        with self.cx.cursor() as c:
            c.execute("SELECT state FROM s64.class_property WHERE hex=%s", (hx,))
            r = c.fetchone(); return r[0] if r else None
    def bind_identity(self, cls, eng, contact_id, hx):
        rec = self.store.find(hx)
        if not rec: return 8, None
        if (rec[0], rec[1]) != (cls, eng): return 7, None
        rc, dest = self._route_ok(cls, eng)
        if rc: return rc, None
        st, cur = self._call(dest, "/contact/get?id=" + str(contact_id), None, "GET")
        if st != 200: return 14, None
        if (cur.get("array_options") or {}).get("options_s64_id"):
            return 1006, "contact already bound"
        if self.store.binding_of_contact(contact_id):
            return 1006, "contact already bound (local)"
        if self.store.binding_of_hex(hx):
            return 1006, "identity already bound to contact %s" % self.store.binding_of_hex(hx)
        st2, obj = self._call(dest, "/contact/update",
                              {"id": contact_id, "array_options": {"options_s64_id": hx}})
        if st2 != 200: return 21, None
        self.store.add_binding(contact_id, cls, eng, hx)
        return 0, "bound contact %s -> %s" % (contact_id, hx)

    def set_state(self, hx, state):
        with self.cx.cursor() as c:
            c.execute("UPDATE s64.class_property SET state=%s WHERE hex=%s", (state, hx))
            n = c.rowcount
        if n == 0: self.cx.rollback(); return False
        self.cx.commit(); return True

class S64Service:
    def __init__(self, lib, store, vet_path=None):
        self.lib, self.store = lib, store
        self.vet = {}
        self.epoch = {}
        data = json.load(open(vet_path or VET_PATH))
        seen = set()
        for r in data["virtual_engine_table"]:
            veid = int(r["virtual_engine_id"])
            if veid in seen: raise ValueError("duplicate VEID")
            seen.add(veid)
            cls, eng = veid >> 21, veid & 0x1FFFFF
            if int(r["class"], 2) != cls: raise ValueError("class/VEID mismatch")
            STATES = {"STATE_UNALLOCATED": 1, "STATE_ACTIVE": 2, "STATE_QUARANTINED": 3,
                      "STATE_DE_VERIFYING": 4, "STATE_HE_SANITIZING": 5,
                      "STATE_RECLAIM_COMMIT": 6, "STATE_EXHAUSTED": 7,
                      "STATE_RETIRED_PERMANENT": 8}
            st = STATES.get(r.get("lifecycle_state", ""), 0)
            lib.add_engine(cls, eng, r["engine_identifier"], st, True)
            self.vet[(cls, eng)] = r
            self.epoch[(cls, eng)] = int(r.get("generation_epoch", 1))
        self.drift = store.watermark_drift()

    def _post(self, dest, payload):
        req = urllib.request.Request("http://" + dest + "/insert",
                                     data=json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            return json.loads(resp.read())

    def insert(self, hx, engine=None):
        code, f, _ = self.lib.validate(hx)
        if code: return code
        if engine is not None and engine != f.engine: return 23
        if self.store.find(hx): return 9
        rc, dest = self.lib.route(f.cls, f.engine)
        if rc: return rc
        ac = self.lib.can_allocate(f.cls, f.engine)
        if ac: return ac
        try:
            resp = self._post(dest, {"local": f.local, "hex": hx.upper(), "role": f.role})
        except Exception:
            return 14
        if not resp.get("ok"): return 21
        if self.store.current_epoch(f.cls, f.engine) != self.epoch.get((f.cls, f.engine), 1):
            return 19
        if not self.store.record_central(f.cls, f.engine, f.local, hx.upper(), f.role, dest,
                                         self.epoch.get((f.cls, f.engine), 1)):
            return 19
        return 0

    def allocate(self, cls, engine=None):
        if self.drift:
            return 1008, None
        if engine is not None and not (0 <= engine <= 2097151):
            return 23, None
        if engine is None:
            pool = [k for k in self.vet if k[0] == cls]
            if len(pool) != 1:
                return 1003, None
            engine = pool[0][1]
        rc, dest = self.lib.route(cls, engine)
        if rc:
            return rc, None
        ac = self.lib.can_allocate(cls, engine)
        if ac:
            return ac, None
        ep = self.epoch.get((cls, engine), 1)
        loc = self.store.tx_next(cls, engine, ep)
        if loc is None:
            return 19, None
        hx = "%016X" % self.lib.build(cls, engine, loc, 1)
        if not self.store.reserve(cls, engine, loc, hx, 1, dest, ep):
            return 19, None
        st, obj = self._call(dest, "/insert", {"local": loc, "hex": hx, "role": 1})
        if not obj.get("ok"):
            ok = self.store.cancel(cls, engine, loc)
            return (21 if ok else 1007), None
        if not self.store.confirm(cls, engine, loc):
            return 1007, None
        return 0, hx

    def insert(self, hx, engine=None):
        code, f, _ = self.lib.validate(hx)
        if code: return code
        if engine is not None and engine != f.engine: return 23
        if self.store.find(hx): return 9
        rc, dest = self.lib.route(f.cls, f.engine)
        if rc: return rc
        ac = self.lib.can_allocate(f.cls, f.engine)
        if ac: return ac
        try:
            resp = self._post(dest, {"local": f.local, "hex": hx.upper(), "role": f.role})
        except Exception:
            return 14
        if not resp.get("ok"): return 21
        if self.store.current_epoch(f.cls, f.engine) != self.epoch.get((f.cls, f.engine), 1):
            return 19
        if not self.store.record_central(f.cls, f.engine, f.local, hx.upper(), f.role, dest,
                                         self.epoch.get((f.cls, f.engine), 1)):
            return 19
        return 0

    def validate(self, hx):
        code, f, _ = self.lib.validate(hx)
        if code: return code
        rec = self.store.find(hx)
        if not rec or rec[6] == "pending": return 8
        if f.cls != rec[0]: return 7
        rc, _ = self.lib.route(f.cls, f.engine)
        return rc

    def bind_identity(self, cls, eng, contact_id, hx):
        rec = self.store.find(hx)
        if not rec: return 8, None
        if (rec[0], rec[1]) != (cls, eng): return 7, None
        rc, dest = self._route_ok(cls, eng)
        if rc: return rc, None
        st, cur = self._call(dest, "/contact/get?id=" + str(contact_id), None, "GET")
        if st != 200: return 14, None
        if (cur.get("array_options") or {}).get("options_s64_id"):
            return 1006, "contact already bound"
        if self.store.binding_of_contact(contact_id):
            return 1006, "contact already bound (local)"
        if self.store.binding_of_hex(hx):
            return 1006, "identity already bound to contact %s" % self.store.binding_of_hex(hx)
        st2, obj = self._call(dest, "/contact/update",
                              {"id": contact_id, "array_options": {"options_s64_id": hx}})
        if st2 != 200: return 21, None
        self.store.add_binding(contact_id, cls, eng, hx)
        return 0, "bound contact %s -> %s" % (contact_id, hx)

    def set_state(self, hx, state):
        if self.store.state_of(hx) is None: return 8
        return 0 if self.store.set_state(hx, state) else 8

    def _call(self, dest, path, payload=None, method="POST"):
        req = urllib.request.Request("http://" + dest + path,
              data=json.dumps(payload).encode() if payload is not None else None,
              method=method, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            try: return e.code, json.loads(e.read().decode())
            except Exception: return e.code, {}
        except Exception:
            return 0, {}

    def _route_ok(self, cls, eng):
        rc, dest = self.lib.route(cls, eng)
        if rc: return rc, None
        ac = self.lib.can_allocate(cls, eng)
        if ac: return ac, None
        return 0, dest

    def contact_create(self, eng, payload):
        rc, dest = self._route_ok(1, eng)
        if rc: return rc, None
        st, obj = self._call(dest, "/contact/create", payload)
        return (0 if st == 200 else 21), obj

    def contact_read(self, eng, key, value):
        rc, dest = self._route_ok(1, eng)
        if rc: return rc, None
        st, obj = self._call(dest, "/contact/get?" + key + "=" + urllib.parse.quote(str(value)), None, "GET")
        return (0 if st == 200 else 14), obj

    def contact_update(self, eng, payload):
        rc, dest = self._route_ok(1, eng)
        if rc: return rc, None
        st, obj = self._call(dest, "/contact/update", payload)
        return (0 if st == 200 else 21), obj

def make_log_path():
    return os.path.join("logs", "s64_%s.log" % datetime.datetime.now().strftime("%Y%m%d"))
