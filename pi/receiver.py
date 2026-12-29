from datetime import datetime

import serial

import database

states = ["free", "occupied", "away", "reserved"]
status_every_seconds = 5


def parse(line):
    parts = line.split(",")
    if len(parts) != 2 or parts[0] not in states or not parts[1].isdigit():
        return None
    return parts[0], int(parts[1])


class Recorder:
    def __init__(self, db):
        self.db = db
        self.last_state = None
        self.last_seen = None
        self.last_saved = None

        reading = database.last_reading(db)
        status = database.last_status(db)
        if reading:
            self.last_state = reading[1]
            self.last_seen = datetime.fromisoformat(status[0] if status else reading[0])

    def record(self, state, noise, now):
        if self.last_seen and self.last_state != "offline" and database.is_offline(self.last_seen, now):
            database.save_reading(self.db, self.last_seen, "offline", 0)
            self.last_state = "offline"

        changed = state != self.last_state
        if changed:
            database.save_reading(self.db, now, state, noise)
            self.last_state = state

        if changed or self.last_saved is None or (now - self.last_saved).total_seconds() >= status_every_seconds:
            database.save_status(self.db, now, noise)
            self.last_saved = now

        self.last_seen = now
        return changed


def main():
    port = serial.Serial("/dev/ttyAMA0", 115200, timeout=2)
    recorder = Recorder(database.connect())
    print("Listening for the micro:bit. Press Ctrl + C to stop.")

    while True:
        message = parse(port.readline().decode(errors="ignore").strip())
        if message is None:
            continue

        state, noise = message
        now = datetime.now()
        if recorder.record(state, noise, now):
            print("Saved:", database.to_text(now), state, noise)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")
