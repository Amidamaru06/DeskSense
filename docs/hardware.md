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

## Power: Raspberry Pi 5 to micro:bit

| Raspberry Pi 5 pin | Function | Breakout board |
|---|---|---|
| Pin 1 | 3.3V | Any red (3V3) pin |
| Pin 9 | GND | Any black (GND) pin |

Both pins are in the inner column of the Pi's 40-pin header (odd-numbered pins). Run `pinout` on the Pi to view the full map.

## Data link: micro:bit to Raspberry Pi 5

| Breakout board | Raspberry Pi 5 pin | Function |
|---|---|---|
| P0 (IO) | Pin 10 (GPIO 15) | micro:bit sends, Pi receives |

Pin 10 is directly beside pin 9. The same column also holds the 5V pins (2 and 4), which must never be connected to the micro:bit.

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
