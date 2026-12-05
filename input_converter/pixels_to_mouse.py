import time
import math
import pydirectinput
import win32api,win32con

HORIZONTAL_FOV = 106.26   # CS2 horizontal FOV on 16:9
SENS = 1.73                # in-game sensitivity (set this to match your game)

M_YAW = 0.022             # Source engine degrees per count at sens 1.0
SCREEN_W = 1920           # game resolution width

DEG_PER_COUNT = SENS * M_YAW

# Fractional counts carried over between moves so rounding error doesn't build up
_rem_x = 0.0
_rem_y = 0.0


def pixels_to_counts(dx, dy, screen_w=SCREEN_W, sens=SENS, hfov=HORIZONTAL_FOV):
    """Convert a pixel offset from screen center into raw mouse counts."""
    f = (screen_w / 2) / math.tan(math.radians(hfov) / 2)
    fy = (screen_w / 2) / math.tan(math.radians(73.74) / 2)

    yaw_deg = math.degrees(math.atan(dx / f))
    pitch_deg = math.degrees(math.atan(dy / f))

    deg_per_count = sens * M_YAW

    return yaw_deg / deg_per_count, pitch_deg / deg_per_count


def move_mouse_relative_old(counts_x, counts_y):
    global _rem_x, _rem_y
    counts_x += _rem_x
    counts_y += _rem_y
    ix, iy = round(counts_x), round(counts_y)
    _rem_x, _rem_y = counts_x - ix, counts_y - iy
    pydirectinput.moveRel(ix, iy, relative=True, _pause=False)

def move_mouse_relative(dx, dy):
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, int(dx), int(dy), 15, 15)


def shoot():
    pydirectinput.mouseDown(button="left")
    time.sleep(0.2)
    pydirectinput.mouseUp(button="left")


if __name__ == "__main__":
    print(f"Counts for a 360 turn: {360 / DEG_PER_COUNT:.1f}")

    dx = int(input("dx (horizontal pixels from center, + is right): "))
    dy = int(input("dy (vertical pixels from center, + is down): "))
    print(f"Moving by ({dx}, {dy}) px, starting in 5s...")
    time.sleep(5)

    cx, cy = pixels_to_counts(dx, dy)
    print(cx, cy)
    move_mouse_relative(cx, cy)
    print("Done.")