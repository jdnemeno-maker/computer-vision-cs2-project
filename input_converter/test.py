import os

from pynput import keyboard
from pynput.mouse import Controller

mouse = Controller()
MOVE_DISTANCE = 20


def move_up():
    mouse.move(0, -MOVE_DISTANCE)


def move_down():
    mouse.move(0, MOVE_DISTANCE)


def move_left():
    mouse.move(-MOVE_DISTANCE, 0)


def move_right():
    mouse.move(MOVE_DISTANCE, 0)


def on_press(key):
    if isinstance(key, keyboard.KeyCode) and key.char:
        if key.char == "8":
            move_up()
        elif key.char == "2":
            move_down()
        elif key.char == "4":
            move_left()
        elif key.char == "6":
            move_right()

    if key == keyboard.Key.up:
        move_up()
    elif key == keyboard.Key.down:
        move_down()
    elif key == keyboard.Key.left:
        move_left()
    elif key == keyboard.Key.right:
        move_right()


def main():
    print("Use keypad 8, 2, 4, or 6 to move the mouse. Press Esc to exit.")

    def on_press_with_exit(key):
        if key == keyboard.Key.esc:
            return False
        on_press(key)

    with keyboard.Listener(on_press=on_press_with_exit) as listener:
        listener.join()


if __name__ == "__main__":
    main()