
import win32api,win32con
import time
x = 100
y = -50


def click():
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, int(x), int(y), 15, 15)


if __name__ == "__main__":
    time.sleep(5)
    click()