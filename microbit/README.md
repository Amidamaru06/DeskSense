# micro:bit sensor node

MicroPython code for the BBC micro:bit V2.

## Responsibilities

- Measure distance with the HC-SR04 (Trig P13, Echo P14)
- Decide the desk state (`free`, `occupied`, `away`, `reserved`)
- Drive the status LED (P8)
- Button A: reserve the desk and show **R** on the display
- Button B: mark the desk free and show **F** on the display
- Read the noise level from the built-in microphone
- Report the state and noise level to the Pi once per second

See [docs/architecture.md](../docs/architecture.md) for the logic and [docs/hardware.md](../docs/hardware.md) for wiring.

## Flashing

Open `main.py` in [python.microbit.org](https://python.microbit.org), save the `.hex`, and send it with the micro:bit phone app. See the main [README](../README.md#development-workflow).
