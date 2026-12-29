from microbit import *
from machine import time_pulse_us
import utime

threshold_cm = 38
stable_ms = 1000
away_timeout_ms = 2 * 60 * 1000
reserve_timeout_ms = 10 * 60 * 1000
report_every_ms = 1000

slow_blink_ms = 500
fast_blink_ms = 150

echo_timeout_us = 30000

trig = pin13
echo = pin14
led = pin8


def measure_distance():
    trig.write_digital(0)
    utime.sleep_us(2)
    trig.write_digital(1)
    utime.sleep_us(10)
    trig.write_digital(0)
    echo_time = time_pulse_us(echo, 1, echo_timeout_us)
    if echo_time < 0:
        return -1
    return echo_time * 0.0343 / 2


def blink(period_ms, now):
    return 1 if (now // period_ms) % 2 == 0 else 0


class Desk:
    def __init__(self):
        self.state = "free"
        self.left_at = 0
        self.reserved_at = 0

        self.raw_present = False
        self.raw_since = 0
        self.present = False

        self.absent_since_button = True

    def update_presence(self, distance, now):
        raw = distance <= threshold_cm
        if raw != self.raw_present:
            self.raw_present = raw
            self.raw_since = now
        elif now - self.raw_since >= stable_ms:
            self.present = raw

    def press_reserve(self, now):
        self.state = "reserved"
        self.reserved_at = now
        self.absent_since_button = False

    def press_free(self, now):
        self.state = "free"
        self.absent_since_button = False

    def update_state(self, now):
        if not self.present:
            self.absent_since_button = True
        arrived = self.present and self.absent_since_button

        if self.state == "reserved":
            if arrived:
                self.state = "occupied"
            elif now - self.reserved_at >= reserve_timeout_ms:
                self.state = "free"
        elif arrived:
            self.state = "occupied"
        elif self.state == "occupied" and not self.present:
            self.state = "away"
            self.left_at = now
        elif self.state == "away" and now - self.left_at >= away_timeout_ms:
            self.state = "free"

    def led_value(self, now):
        if self.state == "occupied":
            return 1
        if self.state in ("away", "reserved"):
            return blink(slow_blink_ms, now)
        return blink(fast_blink_ms, now)

    def display_letter(self):
        letters = {"occupied": "O", "away": "A", "reserved": "R", "free": "F"}
        return letters[self.state]


uart.init(baudrate=115200, tx=pin0)

desk = Desk()
last_report = 0

while True:
    now = running_time()

    if button_a.was_pressed():
        desk.press_reserve(now)
    if button_b.was_pressed():
        desk.press_free(now)

    distance = measure_distance()
    if distance > 0:
        desk.update_presence(distance, now)
    desk.update_state(now)

    led.write_digital(desk.led_value(now))
    display.show(desk.display_letter())

    if now - last_report >= report_every_ms:
        noise = microphone.sound_level()
        uart.write(desk.state + "," + str(noise) + "\n")
        last_report = now

    sleep(50)
