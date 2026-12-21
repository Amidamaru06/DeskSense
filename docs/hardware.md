# Hardware

## Breakout board header layout

Each micro:bit pin on the breakout board has a column of three header pins:

| Row | Label | Purpose |
|---|---|---|
| Top (white) | IO | Signal |
| Middle (red) | 3V3 | 3.3V power |
| Bottom (black) | GND | Ground |

The board provides **3.3V only** (no 5V).

The micro:bit is inserted with the **LED matrix and buttons A/B facing the header pins**.

## Power: Raspberry Pi 5 → micro:bit

| Raspberry Pi 5 pin | Function | Breakout board |
|---|---|---|
| Pin 1 | 3.3V | Any red (3V3) pin |
| Pin 9 | GND | Any black (GND) pin |

Both pins are in the inner column of the Pi's 40-pin header (odd-numbered pins). Run `pinout` on the Pi to view the full map.

## Ultrasonic sensor (HC-SR04)

| Sensor pin | Breakout board |
|---|---|
| VCC | 3V3 (red) |
| Trig | P13 (IO, labelled SCK) |
| Echo | P14 (IO, labelled MISO) |
| GND | GND (black) |

## Status LED (Keyestudio LED module)

| Module pin | Breakout board |
|---|---|
| G | GND (black) |
| V | 3V3 (red) |
| S | P8 (IO) |

## Safety notes

- **Never connect the Pi's 5V pins (physical pins 2 and 4) to the micro:bit or the breakout board.** The micro:bit runs on 3.3V.
- Power the HC-SR04 from 3.3V only. At 5V its Echo output is 5V, which can damage 3.3V inputs.
- Shut down and unplug the Pi (`sudo shutdown now`) before changing wiring.
- Remove or insert the micro:bit only with the power off.
- Holding the micro:bit V2 reset button for several seconds puts it into a power-off sleep mode. Tap it once to wake it.
