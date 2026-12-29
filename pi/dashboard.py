from datetime import datetime

from flask import Flask, render_template

import database

app = Flask(__name__)


def short_time(text, now):
    time = datetime.fromisoformat(text)
    if time.date() == now.date():
        return time.strftime("%H:%M")
    return time.strftime("%d/%m %H:%M")


def duration(seconds):
    hours, minutes = divmod(seconds // 60, 60)
    if hours == 0:
        return f"{minutes} min"
    return f"{hours} h {minutes} min"


def get_desk(db, now):
    reading = database.last_reading(db)
    if reading is None:
        return {"state": "offline", "message": "No messages from the desk yet",
                "occupied_today": duration(0), "noise": "-", "history": []}

    since, state = reading
    message = "Since " + short_time(since, now)
    status = database.last_status(db)
    last_seen, noise = status if status else (since, "-")
    seen_at = datetime.fromisoformat(last_seen)

    if database.is_offline(seen_at, now):
        state = "offline"
        message = "No messages since " + short_time(last_seen, now)
        noise = "-"

    rows = db.execute("SELECT time, state FROM readings ORDER BY rowid DESC LIMIT 10").fetchall()
    return {
        "state": state,
        "message": message,
        "occupied_today": duration(database.seconds_occupied_today(db, now, seen_at)),
        "noise": noise,
        "history": [(short_time(time, now), old_state) for time, old_state in rows],
    }


@app.route("/")
def home():
    db = database.connect()
    desk = get_desk(db, datetime.now())
    db.close()
    return render_template("index.html", desk=desk)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
