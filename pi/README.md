# Raspberry Pi gateway

Code that runs on the Raspberry Pi 5 (Raspberry Pi OS Lite, headless).

| File | Purpose |
|---|---|
| `receiver.py` | Reads the micro:bit's messages from the serial port and saves them |
| `database.py` | SQLite tables and queries shared by both programs |
| `dashboard.py` | Flask web server that fills in the page with the latest data |
| `templates/index.html` | The dashboard page |
| `static/style.css` | Colours and layout of the page |

## Setup

1. Enable the serial port: run `sudo raspi-config`, open **Interface Options**, then **Serial Port**. Answer **No** to the login shell and **Yes** to the serial hardware, then reboot.
2. Install the libraries in a virtual environment:

```
cd pi
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run

Start each program in its own terminal, from the `pi` folder:

```
.venv/bin/python receiver.py
```

```
.venv/bin/python dashboard.py
```

Then open `http://<address-of-the-pi>:5000` on any device on the same network. `hostname -I` shows the Pi's address.
