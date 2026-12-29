import sqlite3
from datetime import datetime
from pathlib import Path

db_path = Path(__file__).parent / "desksense.db"
offline_after_seconds = 30


def connect():
    db = sqlite3.connect(db_path)
    db.execute("CREATE TABLE IF NOT EXISTS readings (time TEXT, state TEXT, noise INTEGER)")
    db.execute("CREATE TABLE IF NOT EXISTS status (id INTEGER PRIMARY KEY, last_seen TEXT, noise INTEGER)")
    return db


def to_text(time):
    return time.isoformat(sep=" ", timespec="seconds")


def last_reading(db):
    return db.execute("SELECT time, state FROM readings ORDER BY rowid DESC LIMIT 1").fetchone()


def last_status(db):
    return db.execute("SELECT last_seen, noise FROM status WHERE id = 1").fetchone()


def save_reading(db, time, state, noise):
    db.execute("INSERT INTO readings VALUES (?, ?, ?)", (to_text(time), state, noise))
    db.commit()


def save_status(db, time, noise):
    db.execute("INSERT OR REPLACE INTO status VALUES (1, ?, ?)", (to_text(time), noise))
    db.commit()


def is_offline(last_seen, now):
    return (now - last_seen).total_seconds() > offline_after_seconds


def seconds_occupied_today(db, now, end):
    midnight = now.replace(hour=0, minute=0, second=0, microsecond=0)
    rows = db.execute("SELECT time, state FROM readings ORDER BY rowid").fetchall()

    total = 0
    for i, (time, state) in enumerate(rows):
        if state != "occupied":
            continue
        start = max(datetime.fromisoformat(time), midnight)
        stop = datetime.fromisoformat(rows[i + 1][0]) if i + 1 < len(rows) else end
        if stop > start:
            total += (stop - start).total_seconds()
    return int(total)
