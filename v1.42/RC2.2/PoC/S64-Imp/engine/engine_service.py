import argparse, json, os
import urllib.request, urllib.error
import psycopg2
from http.server import BaseHTTPRequestHandler, HTTPServer

SCHEMA = "engine_a"; DSN = ""; DOLI = ""; KEY = ""

def doli(path, payload=None, method=None):
    req = urllib.request.Request(
        DOLI.rstrip("/") + "/api/index.php/" + path,
        data=json.dumps(payload).encode() if payload is not None else None,
        method=method or ("POST" if payload is not None else "GET"),
        headers={"Accept": "application/json", "Content-Type": "application/json",
                 "DOLAPIKEY": KEY})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            body = r.read().decode()
            return r.status, (json.loads(body) if body.strip() else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        try: obj = json.loads(body)
        except Exception: obj = {"raw": body[:200]}
        return e.code, obj
    except Exception as e:
        return 0, {"error": str(e)}

class H(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def log_message(self, fmt, *a):
        print("%s %s %s" % (self.log_date_time_string(), SCHEMA, fmt % a), flush=True)

    def do_GET(self):
        if self.path.startswith("/health"):
            return self._send(200, {"engine": SCHEMA, "status": "ok", "dolibarr": bool(DOLI)})
        if self.path.startswith("/contact/get"):
            if not DOLI: return self._send(501, {"error": "no Dolibarr on this engine"})
            q = self.path.split("?", 1)[1] if "?" in self.path else ""
            p = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
            if "email" in p: return self._send(200, doli("contacts/email/" + p["email"])[1])
            if "id" in p: return self._send(200, doli("contacts/" + p["id"])[1])
            return self._send(400, {"error": "id or email required"})
        if self.path.startswith("/get"):
            q = self.path.split("?", 1)[1] if "?" in self.path else ""
            p = dict(x.split("=", 1) for x in q.split("&") if "=" in x)
            cx = psycopg2.connect(DSN)
            with cx.cursor() as c:
                c.execute("SELECT local_id, hex, role FROM " + SCHEMA +
                          ".identity_records WHERE local_id=%s", (int(p.get("local", -1)),))
                r = c.fetchone()
            cx.close()
            return self._send(200, {"found": bool(r), "record": {"local": r[0], "hex": r[1].strip(),
                                    "role": r[2]} if r else None})
        self._send(404, {"error": "unknown path"})

    def do_POST(self):
        n = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(n) or b"{}")
        if self.path == "/contact/create":
            if not DOLI: return self._send(501, {"error": "no Dolibarr on this engine"})
            code, obj = doli("contacts", body)
            return self._send(200 if code in (200, 201) else 502, obj)
        if self.path == "/contact/update":
            if not DOLI: return self._send(501, {"error": "no Dolibarr on this engine"})
            cid = str(body.pop("id"))
            code, obj = doli("contacts/" + cid, body, method="PUT")
            return self._send(200 if code == 200 else 502, obj)
        if self.path == "/insert":
            try:
                cx = psycopg2.connect(DSN)
                with cx.cursor() as c:
                    c.execute("INSERT INTO " + SCHEMA + ".identity_records"
                              "(local_id,hex,role) VALUES (%s,%s,%s)",
                              (body["local"], body["hex"], body.get("role", 1)))
                cx.commit(); cx.close()
            except Exception as e:
                return self._send(409, {"ok": False, "error": str(e)})
            return self._send(200, {"ok": True, "engine": SCHEMA})
        self._send(404, {"error": "unknown path"})

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("--schema", required=True)
    ap.add_argument("--bind", default="127.0.0.1")
    a = ap.parse_args()
    SCHEMA = a.schema
    DSN = os.environ.get("S64_DSN", "")
    DOLI = os.environ.get("DOLI_URL", "")
    KEY = os.environ.get("DOLI_APIKEY", "")
    print("engine %s on %d dolibarr=%s" % (SCHEMA, a.port, bool(DOLI)), flush=True)
    HTTPServer((a.bind, a.port), H).serve_forever()
