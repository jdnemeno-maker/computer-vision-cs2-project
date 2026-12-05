import math
import time

import detector
import input_converter.pixels_to_mouse as pixels_to_mouse

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080


def convert_coords_to_uv(x, y):
    """Return normalized UV offsets from the screen midpoint.

    Screen coordinates have a top-left origin, so the vertical offset is
    inverted to make positive V point upward.
    """
    u = (x - SCREEN_WIDTH / 2) / SCREEN_WIDTH
    v = (SCREEN_HEIGHT / 2 - y) / SCREEN_HEIGHT
    return u, v

def main():
    image = detector.get_image()
    detector.detect_boxes(image)
    detections = detector.get_current_detections()

    if len(detections) == 0:
        time.sleep(5)
        return

    print(detections)

    heads = []

    for detection in detections:
        head_x = (detection.x1 + detection.x2) / 2
        head_y = detection.y1 + 0.2 * (detection.y2 - detection.y1)

        u, v = convert_coords_to_uv(head_x, head_y)
        heads.append((u, v))

    closest_head = min(
        heads,
        key=lambda head: math.sqrt(head[0] ** 2 + head[1] ** 2),
    )

    cx, cy = pixels_to_mouse.pixels_to_counts(closest_head[0], closest_head[1], SCREEN_WIDTH)

    pixels_to_mouse.move_mouse_relative(cx, cy)
    pixels_to_mouse.shoot()

    time.sleep(1)
    


if __name__ == "__main__":
    while True:
        main()