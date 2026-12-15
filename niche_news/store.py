"""SQLite memory of articles already reported, so each run shows only new items."""
from __future__ import annotations

import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .models import Article


class SeenStore:
    def __init__(self, path: str | Path) -> None:
        self.db = sqlite3.connect(str(path))
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS seen ("
            " key TEXT PRIMARY KEY, title TEXT, first_seen TEXT, score REAL)"
        )

    def is_new(self, a: Article) -> bool:
        return self.db.execute("SELECT 1 FROM seen WHERE key=?", (a.key,)).fetchone() is None

    def mark(self, articles: list[Article]) -> None:
        now = datetime.now(timezone.utc).isoformat()
        self.db.executemany(
            "INSERT OR IGNORE INTO seen VALUES (?,?,?,?)",
            [(a.key, a.title, now, a.score) for a in articles],
        )
        self.db.commit()

    def prune(self, older_than_days: int = 60) -> None:
        cutoff = (datetime.now(timezone.utc) - timedelta(days=older_than_days)).isoformat()
        self.db.execute("DELETE FROM seen WHERE first_seen < ?", (cutoff,))
        self.db.commit()

    def close(self) -> None:
        self.db.close()
