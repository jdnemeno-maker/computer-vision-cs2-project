import ctypes
from ctypes import wintypes

from PIL import ImageGrab


user32 = ctypes.WinDLL("user32", use_last_error=True)


def get_cs2_client_bounds(window_title="Counter-Strike 2"):
    """Return the client-area bounds on screen, or None if the window is absent."""
    hwnd = None

    def enum_windows(handle, _):
        nonlocal hwnd
        length = user32.GetWindowTextLengthW(handle)
        if length:
            title = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(handle, title, length + 1)
            if window_title.lower() in title.value.lower():
                if user32.IsWindowVisible(handle):
                    hwnd = handle
                    return False
        return True

    enum_proc = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)(enum_windows)
    user32.EnumWindows(enum_proc, 0)

    if hwnd is None:
        return None

    rect = wintypes.RECT()
    if not user32.GetClientRect(hwnd, ctypes.byref(rect)):
        raise RuntimeError(f"Could not get the '{window_title}' client bounds")

    point = wintypes.POINT(rect.left, rect.top)
    if not user32.ClientToScreen(hwnd, ctypes.byref(point)):
        raise RuntimeError(f"Could not locate the '{window_title}' client area")

    right = point.x + rect.right - rect.left
    bottom = point.y + rect.bottom - rect.top
    return point.x, point.y, right, bottom


def get_cs2_screenshot(window_title="Counter-Strike 2", *, bounds=None):
    """Capture the Counter-Strike 2 client area and return a PIL image."""
    if bounds is None:
        bounds = get_cs2_client_bounds(window_title)
    if bounds is None:
        raise RuntimeError(f"Could not find a visible window named '{window_title}'")
    return ImageGrab.grab(bbox=bounds, all_screens=True)
