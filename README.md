# DeskSense

> Smart study space monitor: an IoT system that shows whether a study desk is free, built with a BBC micro:bit V2 as an edge sensor node and a Raspberry Pi 5 as the gateway and server.

![micro:bit](https://img.shields.io/badge/micro%3Abit-V2-black)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-5-C51A4A)
![Python](https://img.shields.io/badge/language-Python%20%2F%20MicroPython-3776AB)

---

## How it works

![DeskSense architecture](docs/architecture.png)

1. The **ultrasonic sensor** measures the distance to whoever is sitting at the desk.
2. The **micro:bit** turns those readings into a desk state and shows it on the status LED and its own display. It does this by itself, so the desk keeps working even if the Pi or the link fails.
3. **Button A** reserves the desk and **button B** marks it free.
4. Once a second, the micro:bit reports its **state** and the **noise level** from its built-in microphone to the Pi.
5. The **Raspberry Pi 5** powers the micro:bit, stores the reports and serves a web dashboard.

## Features

- Desk occupancy detection with an ultrasonic sensor
- Status light that stays readable without the server
- Reserve a desk for 10 minutes with button A, shown as **R** on the micro:bit display
- Mark a desk free with button B, shown as **F** on the micro:bit display
- Noise level from the micro:bit's built-in microphone
- Live web dashboard on the Raspberry Pi

### Status light and display

The device uses a single-colour LED, so states are shown with blink patterns. The micro:bit's own display shows a letter for the current state.

| State | Status LED | micro:bit display |
|---|---|---|
| **Occupied** | On | **O** |
| **Away**: someone just left (2 min) | Slow blink | **A** |
| **Reserved**: button A (10 min) | Slow blink | **R** |
| **Free** (also straight away with button B) | Fast blink | **F** |
| **Fault or no power** | Off | |


## Repository structure

```
.
├── microbit/            # MicroPython code for the sensor node
├── pi/                  # Raspberry Pi gateway, storage and dashboard
└── docs/
    ├── architecture.md  # Components, desk state logic, messages
    ├── architecture.png # System diagram
    └── hardware.md      # Wiring tables and safety notes
```
