# ============================================
# Project     : Ultrasonic Distance Meter
#               with I2C LCD Display
# Author      : C. P. Ravi
# Company     : Aislyn Technologies Pvt. Ltd.
# Hardware    : Raspberry Pi + HC-SR04 +
#               16x2 I2C LCD (PCF8574)
# Description : Measures distance using
#               ultrasonic sensor and displays
#               result on LCD with zone alerts
# ============================================

import RPi.GPIO as GPIO
import smbus2
from RPLCD.i2c import CharLCD
import time

# ── Pin Configuration ─────────────────────
TRIG        = 23       # GPIO 23 → Pin 16
ECHO        = 24       # GPIO 24 → Pin 18

# ── LCD Configuration ─────────────────────
I2C_ADDRESS = 0x27
I2C_PORT    = 1
LCD_COLS    = 16
LCD_ROWS    = 2

# ── Distance Zones (cm) ───────────────────
ZONE_NEAR   = 10       # less than 10cm  → DANGER
ZONE_SAFE   = 30       # 10cm to 30cm    → WARNING
                       # more than 30cm  → SAFE


def setup_gpio():
    """Setup GPIO pins for ultrasonic sensor."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)
    GPIO.setup(TRIG, GPIO.OUT)
    GPIO.setup(ECHO, GPIO.IN)
    GPIO.output(TRIG, False)
    time.sleep(0.5)


def setup_lcd():
    """Initialise and return the LCD object."""
    lcd = CharLCD(
        i2c_expander='PCF8574',
        address=I2C_ADDRESS,
        port=I2C_PORT,
        cols=LCD_COLS,
        rows=LCD_ROWS,
        dotsize=8
    )
    lcd.clear()
    return lcd


def get_distance():
    """
    Sends a pulse from TRIG and measures echo time.
    Returns distance in centimeters (float).
    """
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    pulse_start = time.time()
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    pulse_end = time.time()
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150
    distance = round(distance, 2)
    return distance


def get_zone(distance):
    """
    Returns zone label and status based on distance.
    DANGER  → less than 10 cm
    WARNING → 10 cm to 30 cm
    SAFE    → more than 30 cm
    """
    if distance < ZONE_NEAR:
        return "DANGER ", "!! TOO CLOSE !!"
    elif distance < ZONE_SAFE:
        return "WARNING", "  Move Back!   "
    else:
        return "SAFE   ", "  All Clear!   "


def show_welcome(lcd):
    """Display welcome screen on startup."""
    lcd.clear()
    lcd.cursor_pos = (0, 0)
    lcd.write_string("  Distance Meter")
    lcd.cursor_pos = (1, 0)
    lcd.write_string("  Initializing..")
    time.sleep(2)
    lcd.clear()
    lcd.cursor_pos = (0, 0)
    lcd.write_string("  Sensor Ready! ")
    lcd.cursor_pos = (1, 0)
    lcd.write_string(" Point at object")
    time.sleep(2)
    lcd.clear()


def show_distance(lcd, distance, zone_label, zone_msg):
    """
    Display distance and zone status on LCD.
    Row 0 → Dist: XX.XX cm
    Row 1 → Zone status message
    """
    line1 = f"Dist: {distance} cm".ljust(16)
    line2 = zone_msg[:16].ljust(16)
    lcd.cursor_pos = (0, 0)
    lcd.write_string(line1)
    lcd.cursor_pos = (1, 0)
    lcd.write_string(line2)


def show_goodbye(lcd):
    """Display goodbye screen on exit."""
    lcd.clear()
    lcd.cursor_pos = (0, 0)
    lcd.write_string("   Goodbye! :)  ")
    lcd.cursor_pos = (1, 0)
    lcd.write_string("  See You Soon! ")
    time.sleep(2)
    lcd.clear()


def main():
    setup_gpio()
    lcd = setup_lcd()
    show_welcome(lcd)

    try:
        while True:
            distance = get_distance()
            zone_label, zone_msg = get_zone(distance)
            print(f"Distance: {distance:6.2f} cm  |  Zone: {zone_label}")
            show_distance(lcd, distance, zone_label, zone_msg)

            if distance < ZONE_NEAR:
                time.sleep(0.3)
            else:
                time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n[INFO] Stopped by user.")

    finally:
        show_goodbye(lcd)
        lcd.close(clear=True)
        GPIO.cleanup()
        print("[INFO] GPIO cleaned. LCD cleared. Exited cleanly.")


if __name__ == "__main__":
    main()
