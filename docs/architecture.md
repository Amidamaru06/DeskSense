# Architecture

## Components

| Component | Responsibility |
|---|---|
| micro:bit V2 (sensor node) | Read the ultrasonic sensor, microphone and buttons A/B; decide the desk state; drive the status LED and display; report to the Pi |
| Raspberry Pi 5 (gateway) | Power the sensor node; receive reports; store them; serve the dashboard |
| Dashboard | Show live desk status and history |

## Desk state logic (micro:bit)

States: `free`, `occupied`, `away`, `reserved`.

- A person is present when the measured distance is below a **threshold** (set during calibration).
- The state changes only after readings have agreed for **1 second**, so a single bad reading cannot flip it.
- When a person leaves, the desk is **away** for **30 seconds** before becoming **free**.
- Pressing **button A** marks the desk **reserved** for **10 minutes**, and the display shows **R**.
- Pressing **button B** marks the desk **free**, and the display shows **F**.

| State | Status LED | Display |
|---|---|---|
| occupied | On | |
| away | Slow blink | |
| reserved | Slow blink | R |
| free (button B) | Fast blink | F |
| free | Fast blink | |
| fault / no power | Off | |

## Report to the Pi

Once per second the micro:bit sends one line of text containing:

- the desk **state** (`free` / `occupied` / `away` / `reserved`)
- the **noise level** from the built-in microphone (0–255)

`away` and `reserved` look the same on the status LED, but they are reported separately so the dashboard can tell them apart.
