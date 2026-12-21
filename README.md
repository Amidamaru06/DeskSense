# DeskSense

> Smart study space monitor: an IoT system that shows whether a study desk is free, built with a BBC micro:bit V2 as an edge sensor node and a Raspberry Pi 5 as the gateway and server.

![micro:bit](https://img.shields.io/badge/micro%3Abit-V2-black)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-5-C51A4A)
![Python](https://img.shields.io/badge/language-Python%20%2F%20MicroPython-3776AB)

---

## The problem

Every student knows the routine: walk the whole library looking for a free desk. DeskSense puts a small sensor node on each desk. A status light shows at a glance whether the desk is taken, and the data is collected on a central server for a live dashboard.

## How it works

```mermaid
flowchart LR
    P[Person at desk] -->|ultrasonic echo| S[HC-SR04 sensor]
    S -->|distance| M["micro:bit V2<br/>decides desk state"]
    MIC[Built-in microphone] -->|noise level| M
    BA[Button A] -->|reserve| M
    BB[Button B] -->|mark free| M
    M -->|blink pattern| L[Status LED]
    M -->|R / F letter| D[5x5 LED display]
    M -->|state + noise, once per second| PI[Raspberry Pi 5]
    PI -.->|3.3V power| M
    PI --> DB[(Storage)]
    DB --> W[Web dashboard]
```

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

The device uses a single-colour LED, so states are shown with blink patterns. The micro:bit's own display shows a letter for button actions.

| State | Status LED | micro:bit display |
|---|---|---|
| **Occupied** | On | |
| **Away**: someone just left (30 s) | Slow blink | |
| **Reserved**: button A (10 min) | Slow blink | **R** |
| **Free**: marked with button B | Fast blink | **F** |
| **Free** | Fast blink | |
| **Fault or no power** | Off | |

## Hardware

| Component | Role |
|---|---|
| BBC micro:bit V2 | Edge sensor node: desk state logic, microphone, buttons, display |
| micro:bit breakout board (IO / 3V3 / GND headers) | Access to micro:bit pins |
| HC-SR04 ultrasonic sensor | Detects a person at the desk |
| Keyestudio LED module | Status light |
| Raspberry Pi 5 (Raspberry Pi OS Lite, headless) | Powers the node; gateway, storage and dashboard |
| Female-female jumper wires | Connections |

Full wiring and safety notes: [docs/hardware.md](docs/hardware.md).

## Development workflow

The micro:bit is powered from the Pi's 3.3V pin and programmed **over Bluetooth**, with no USB cable.

1. Write MicroPython code in [python.microbit.org](https://python.microbit.org) on a laptop.
2. **Save** to get a `.hex` file.
3. Transfer the `.hex` to a phone.
4. Flash it with the official **micro:bit** app (**Send to micro:bit**). Put the micro:bit into pairing mode if asked: hold **A + B**, tap **reset**, keep holding until the pattern appears.

## Repository structure

```
.
├── microbit/          # MicroPython code for the sensor node
├── pi/                # Raspberry Pi gateway, storage and dashboard
└── docs/
    ├── architecture.md  # Components, desk state logic, messages
    └── hardware.md      # Wiring tables and safety notes
```
