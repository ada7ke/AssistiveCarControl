import serial
import time

ARDUINO_PORT = "COM3"
BAUD_RATE = 115200

arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
time.sleep(2)

print("Commands: LED_ON, LED_OFF, or STOP.")
print("Type q to quit.")

while True:
    command = input("Command: ").strip()

    if command == "q":
        break

    arduino.write((command + "\n").encode("utf-8"))
    print("Sent:", command)

arduino.write(b"STOP\n")
arduino.close()