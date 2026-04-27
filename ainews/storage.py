
import sqlite3
import os
import time
from datetime import datetime

DB_PATH = os.environ.get("SPORTS_DB_PATH", "sports_news.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            url TEXT PRIMARY KEY,
            title TEXT,
            source TEXT,
            published TIMESTAMP,
            relevance_score REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS processed (
            url TEXT PRIMARY KEY,
            processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def is_seen(url: str) -> bool:
    if not url:
        return True
    conn = get_db()
    row = conn.execute("SELECT 1 FROM processed WHERE url = ?", (url,)).fetchone()
    conn.close()
    return row is not None

def mark_seen(url: str):
    if not url:
        return
    conn = get_db()
    conn.execute("INSERT OR IGNORE INTO processed (url) VALUES (?)", (url,))
    conn.commit()
    conn.close()

def get_stats():
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) as c FROM processed").fetchone()["c"]
    recent = conn.execute("SELECT COUNT(*) as c FROM processed WHERE processed_at > datetime('now', '-7 days')").fetchone()["c"]
    conn.close()
    return {"total": total, "last_7_days": recent}
