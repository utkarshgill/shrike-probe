from machine import Pin
import time

led = Pin(4, Pin.OUT)  # onboard LED on GPIO 25

while True:
	led.toggle()   # switch state
	time.sleep(1)
