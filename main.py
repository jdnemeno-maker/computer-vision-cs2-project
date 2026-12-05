import math
import time

import detector
import input_converter.pixels_to_mouse as pixels_to_mouse


### CONFIGURE THIS TO MATCH YOUR GAME SETTINGS ###
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080

HORIZONTAL_FOV = 106.26   # 106.26 is the default CS2 horizontal FOV on 16:9 resolution
SENS = 1.73                # in-game sensitivity
###


def convert_coords_to_uv(x, y):
    """Return the pixel offset from the screen center as (u, v)."""
    dx = x - SCREEN_WIDTH / 2
    dy = y - SCREEN_HEIGHT / 2
    return dx, dy


def main():
    image = detector.get_image()
    detector.detect_boxes(image)
    detections = detector.get_current_detections()

    if len(detections) == 0:
        time.sleep(0.1)
        return

    print(detections)

    heads = []

    for detection in detections:
        head_x = (detection.x1 + detection.x2) / 2
        head_y = detection.y1 + 0.4 * (detection.y2 - detection.y1)

        u, v = convert_coords_to_uv(head_x, head_y)
        heads.append((u, v))

    closest_head = min(
        heads,
        key=lambda head: math.sqrt(head[0] ** 2 + head[1] ** 2),
    )

    cx, cy = pixels_to_mouse.pixels_to_counts(closest_head[0], closest_head[1], SCREEN_WIDTH, SENS, HORIZONTAL_FOV)

    print(closest_head)

    pixels_to_mouse.move_mouse_relative(cx, cy)
    pixels_to_mouse.shoot()

    time.sleep(0.1)
    


if __name__ == "__main__":
    while True:
        main()