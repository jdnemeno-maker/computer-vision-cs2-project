import time
import pydirectinput

def move_mouse_relative(dx, dy):
    pydirectinput.moveRel(dx, dy, relative=True, _pause=False)

# This is a test to see if this piece of code does a 360 degree turn (it should)
if __name__ == "__main__":
    SENS = float(input("In-game sensitivity: "))
    total = int(360 / (0.022 * SENS))
    print(f"Sending {total} counts (should be one full 360° turn). Focus the game, starting in 5s...")
    time.sleep(5)
    step = 100
    for _ in range(total // step):
        move_mouse_relative(step, 0)
        time.sleep(0.001)
    print("Done.")
