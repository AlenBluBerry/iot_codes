import RPi.GPIO as GPIO
import time

# Pin numbers (change according to your wiring)
LED1_PIN = 17  # GPIO17
LED2_PIN = 27  # GPIO27

# Setup
GPIO.setmode(GPIO.BCM)  # Use BCM pin numbering
GPIO.setup(LED1_PIN, GPIO.OUT)
GPIO.setup(LED2_PIN, GPIO.OUT)

try:
    while True:
        # Turn both LEDs on
        GPIO.output(LED1_PIN, GPIO.HIGH)
        GPIO.output(LED2_PIN, GPIO.HIGH)
        time.sleep(1)  # Wait 1 second

        # Turn both LEDs off
        GPIO.output(LED1_PIN, GPIO.LOW)
        GPIO.output(LED2_PIN, GPIO.LOW)
        time.sleep(1)  # Wait 1 second

