import hashlib
import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Lead:
    name: str
    phone: str
    source: str
    comment: str = ""
    email: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    @property
    def fingerprint(self) -> str:
        key = f"{self.phone.strip()}-{self.email.strip().lower()}"
        return hashlib.md5(key.encode()).hexdigest()


@contextmanager
def get_conn():
    conn = sqlite3.connect("data/leads.db")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fingerprint TEXT UNIQUE NOT NULL,
                name TEXT,
                phone TEXT,
                email TEXT,
                source TEXT,
                comment TEXT,
                created_at TEXT
            )
        """)


def is_duplicate(lead: Lead) -> bool:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT id FROM leads WHERE fingerprint = ?", (lead.fingerprint,)
        ).fetchone()
        return row is not None


def save_lead(lead: Lead) -> bool:
    """Returns True if saved, False if duplicate."""
    if is_duplicate(lead):
        return False
    with get_conn() as conn:
        conn.execute(
            """INSERT INTO leads (fingerprint, name, phone, email, source, comment, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (lead.fingerprint, lead.name, lead.phone, lead.email,
             lead.source, lead.comment, lead.created_at),
        )
    return True
