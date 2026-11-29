"""
Basic Arm Control Code:

My basic arm control code for the 5-axis robot arm driven by 6 Feetech bus servos, and it uses my keyboard as input.

Each servo has two keys, they control the servo's movement. One of the keys turns it one way, the other turns it the other way.
Releasing the keys stops the servo where it is.
Here's a reference for which keys control which servo so I don't forget:

    Q / A  -> Servo 1  Base rotate
    W / S  -> Servo 2  Green link
    E / D  -> Servo 3  Pink link
    R / F  -> Servo 4  Red link rotate
    T / G  -> Servo 5  Mint link
    Y / H  -> Servo 6  Claw
    Esc    -> turns off all the motors

I haven't tested any of this code yet on actual hardware so I am not sure if it will work. 

Install onto the computer:  pip install feetech-servo-sdk pynput
Run in Command Prompt:      python basic_arm_control_code.py
"""

import time
import scservo_sdk as scs          # That is Feetech's official servo library
from pynput import keyboard        # finds out which keys are held

# Settings
PORT = "COM3"          # USB port of the servo adapter (placeholder, I will change this to the port when I plug in the Wavshare baord which I haven't done yet)
BAUD = 1_000_000       # Feetech default baud rate
LOOP_HZ = 50           # how many times per second the loop runs
SPEED = 500            # how fast a held key moves a servo, in encoder ticks per second
                       # (4096 ticks is one full turn of the servo)

# This is the key, it maps the keys on my keyboard to (servo ID, direction)
KEYS = {
    "q": (1, +1), "a": (1, -1),   # base rotate joint
    "w": (2, +1), "s": (2, -1),   # green link
    "e": (3, +1), "d": (3, -1),   # pink link
    "r": (4, +1), "f": (4, -1),   # red link roll
    "t": (5, +1), "g": (5, -1),   # mint link
    "y": (6, +1), "h": (6, -1),   # claw
}
SERVO_IDS = [1, 2, 3, 4, 5, 6]

# These are the servo memory addresses, i got them from the Feetech STS control table
TORQUE_ENABLE = 40     # When you tell it "1" it makes motor on, "0" makes motor off
GOAL_POSITION = 42     # That's where I tell the servo to go
PRESENT_POSITION = 56  # That's where the servo says it is

# Connect
port = scs.PortHandler(PORT)
servo = scs.PacketHandler(0)
port.openPort()
port.setBaudRate(BAUD)

# This starts each servo's target position at its current position so that it doesn't move unpredictably when I turn it on.
target = {}
for sid in SERVO_IDS:
    position, _, _ = servo.read2ByteTxRx(port, sid, PRESENT_POSITION)
    target[sid] = position
    servo.write1ByteTxRx(port, sid, TORQUE_ENABLE, 1)   # turn the motor on

# In one message, this sends all the target positions to the servos all at the same time.
writer = scs.GroupSyncWrite(port, servo, GOAL_POSITION, 2)

# Keyboard input
held = set() # the keys that are currently held down
running = True

def on_press(key):
    global running
    if key == keyboard.Key.esc:
        running = False
    elif hasattr(key, "char") and key.char:
        held.add(key.char.lower())

def on_release(key):
    if hasattr(key, "char") and key.char:
        held.discard(key.char.lower())

keyboard.Listener(on_press=on_press, on_release=on_release).start()
print("Hold Q/A W/S E/D R/F T/G Y/H to move. Press Esc to quit.")

# Main loop
step = SPEED / LOOP_HZ # How many ticks to move per loop
while running:
    # Moves the target of every servo whose key is held
    for k in list(held):
        if k in KEYS:
            sid, direction = KEYS[k]
            target[sid] += direction * step

    # Sends all the target positions to the servos at the same time
    writer.clearParam()
    for sid in SERVO_IDS:
        t = int(target[sid])
        t = max(0, min(4095, t)) # makes sure that the target is inside the servo's range of motion
        writer.addParam(sid, [t & 0xFF, (t >> 8) & 0xFF])
    writer.txPacket()

    time.sleep(1 / LOOP_HZ) # It pauses the loop for a little bit so it doesn't overload the CPU

# Shutting down
for sid in SERVO_IDS:
    servo.write1ByteTxRx(port, sid, TORQUE_ENABLE, 0) # turn all the motors off
port.closePort()
print("Stopped.")