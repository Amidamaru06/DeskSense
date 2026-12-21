# Raspberry Pi gateway

Code that runs on the Raspberry Pi 5 (Raspberry Pi OS Lite, headless).

## Responsibilities

- Power the micro:bit sensor node (3.3V, see [docs/hardware.md](../docs/hardware.md))
- Receive the micro:bit's once-per-second reports
- Store them
- Serve a web dashboard showing live desk status and history
