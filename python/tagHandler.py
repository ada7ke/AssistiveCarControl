from time import sleep
from pupil_apriltags import Detector
import numpy as np
import serial, cv2, keyboard

# intialize communication with Arduino
ARDUINO_PORT = "COM3"
BAUD_RATE = 115200
arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
sleep(2)

last_a_pressed = False
last_d_pressed = False
last_command = ""

def send_command(command):
    print("Sending:", command)
    arduino.write((command + "\n").encode("utf-8"))
    sleep(0.1)

# intialize AprilTag detector
april_detector = Detector(
    families="tag36h11",
    nthreads=1,
    quad_decimate=1.0,
    quad_sigma=0.0,
    refine_edges=1,
    decode_sharpening=0.25,
    debug=0
)

def get_tag_rotation(tag):
    pt1 = tag.corners[0]
    pt2 = tag.corners[1]
    dx = pt2[0] - pt1[0]
    dy = pt2[1] - pt1[1]

    angle = np.arctan2(dy, dx)
    return angle

width = 640
height = 480
cx = width // 2
cy = int(height * 0.75)

buttons = ["LEFT", "GO", "BACK", "RIGHT"]
button_width = width // 4
selected = -1
press_time = None
long_hold_threshold = 1  # seconds
holding = False

cf = cv2.VideoCapture(0)
cv2.namedWindow("Camera Feed")

try:
    while True:
        ret, frame = cf.read()
        frame = cv2.resize(frame, (width, height))
        mirror = cv2.flip(frame, 1)

        mono = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        apriltags = april_detector.detect(mono)

        if len(apriltags) > 0:
            tag = apriltags[0]
            angle = get_tag_rotation(tag)

            cx = int(width/2 + angle * -500)
        cx = max(0, min(width-1, cx))

        hover = -1
        for i in range(4):
            x1 = i * button_width
            x2 = x1 + button_width

            hover = i if x1 < cx < x2 else hover
            if selected == i:
                color = (0,255,0) # green
            elif hover == i:
                color = (0,255,255) # yellow
            else:
                color = (0,0,0)

            cv2.rectangle(mirror, (x1, int(height*0.65)), (x2, height), color, -1)
            cv2.putText(mirror, buttons[i], (x1+20, int(height*0.85)),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.circle(mirror, (cx, cy), 10, (0,0,255), -1)

        a_pressed = keyboard.is_pressed("a")
        d_pressed = keyboard.is_pressed("d")
        if a_pressed and not last_a_pressed:
            send_command("SLOWDOWN")
            last_a_pressed = a_pressed
        if d_pressed and not last_d_pressed:
            send_command("SPEEDUP")
            last_d_pressed = d_pressed

        if keyboard.is_pressed("s"):
            selected = hover
        else:
            selected = -1
        
        if selected == -1:
            command = "STOP"
        elif selected == 0:
            command = "LEFT"
        elif selected == 1:
            command = "GO"
        elif selected == 2:
            command = "BACK"
        elif selected == 3:
            command = "RIGHT"
            
        if command != last_command:
            send_command(command)
            last_command = command

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

        cv2.imshow("Camera Feed", mirror)
            
except KeyboardInterrupt:
    cf.release()
    cv2.destroyAllWindows()
    send_command("STOP")
    print("program stopped")

arduino.close()