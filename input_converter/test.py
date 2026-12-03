import time
import pydirectinput
from pynput import keyboard

MOVE_DISTANCE = 5
TICK_INTERVAL = 0.002

pydirectinput.PAUSE = 0

pressed = set()

MOVE_KEYS = {
    keyboard.Key.up: (0, -1),
    keyboard.Key.down: (0, 1),
    keyboard.Key.left: (-1, 0),
    keyboard.Key.right: (1, 0),
}


def on_press(key):
    if key == keyboard.Key.esc:
        return False  # stops the listener
    if key in MOVE_KEYS:
        pressed.add(key)


def on_release(key):
    pressed.discard(key)


def main():
    print("Use arrow keys to move the mouse. Press Esc to exit.")

    listener = keyboard.Listener(on_press=on_press, on_release=on_release)
    listener.start()

    try:
        while listener.running:
            dx = dy = 0
            for key in tuple(pressed):  # copy so the listener thread can't mutate mid-iteration
                kx, ky = MOVE_KEYS[key]
                dx += kx
                dy += ky

            if dx or dy:
                pydirectinput.moveRel(dx * MOVE_DISTANCE, dy * MOVE_DISTANCE, relative=True)

            time.sleep(TICK_INTERVAL)
    except KeyboardInterrupt:
        listener.stop()


if __name__ == "__main__":
    main()