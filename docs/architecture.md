# Architecture

## Components

| Component | Responsibility |
|---|---|
| micro:bit V2 (sensor node) | Read the ultrasonic sensor, microphone and buttons A/B; decide the desk state; drive the status LED and display; report to the Pi |
| Raspberry Pi 5 (gateway) | Power the sensor node; receive reports; store them; serve the dashboard |
| Dashboard | Show live desk status and history |

## Desk state logic (micro:bit)

States: `free`, `occupied`, `away`, `reserved`.

- A person is present when the measured distance is below **38 cm**. Calibration: sitting reads 10–24 cm, the empty chair about 42 cm.
- The state changes only after readings have agreed for **1 second**, so a single bad reading cannot flip it.
- When a person leaves, the desk is **away** for **2 minutes** before becoming **free**.
- Leaning back can read further than the empty chair (about 90 cm), so it can't be caught by the threshold. The away wait covers it: if the person comes back close within 2 minutes, the desk returns to **occupied**.
- Pressing **button A** marks the desk **reserved** for **10 minutes**, and the display shows **R** for the whole reservation.
- Pressing **button B** marks the desk **free** straight away, skipping the away wait, and the display shows **F**.
- After either button press, the person who pressed it is usually still at the desk. The desk only counts a new arrival once it has been empty first.
- Failed readings (no echo within 30 ms) are ignored.

| State | Status LED | Display |
|---|---|---|
| occupied | On | O |
| away | Slow blink | A |
| reserved | Slow blink | R |
| free (also straight away with button B) | Fast blink | F |
| fault / no power | Off | |

## Report to the Pi

Once per second the micro:bit sends one line of text over a serial wire (UART, 115200 baud), `state,noise`, for example `occupied,45`:

- the desk **state** (`free` / `occupied` / `away` / `reserved`)
- the **noise level** from the built-in microphone (0–255)

`away` and `reserved` look the same on the status LED, but they are reported separately so the dashboard can tell them apart.

## Storage (Raspberry Pi)

`receiver.py` checks each message, ignores broken ones, and writes to a SQLite database with two tables:

| Table | Contents | Written |
|---|---|---|
| `readings` | time, state, noise | Only when the state changes |
| `status` | time of the last message, noise | On every change and every 5 seconds, always the same single row |

If no message arrives for 30 seconds, the desk counts as **offline**. The gap is also saved in `readings`, so it is not counted as occupied time.

## Dashboard

`dashboard.py` reads the database and fills in the HTML page on the server, so the page needs no JavaScript. The page reloads itself every 5 seconds and shows the current state, the time occupied today, the latest noise level and the last 10 changes.
