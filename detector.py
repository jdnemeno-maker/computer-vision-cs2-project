import tkinter as tk
from typing import NamedTuple
import time
from PIL import Image, ImageDraw, ImageFont, ImageTk
from ultralytics import YOLO
import image_grabber

MODEL_PATH = r"weights\cs2_yolov10s.pt"
MODEL_INPUT_SCALE = 0.3
PREVIEW_TITLE = "Object Detection Preview"
MAX_PREVIEW_SIZE = (1280, 720)
PREVIEW_REFRESH_MS = 1
WINDOW_CHECK_MS = 500

class Detection(NamedTuple):
    x1: float
    y1: float
    x2: float
    y2: float
    label: str


current_detections: list[Detection] = []


MODEL = YOLO(MODEL_PATH)


def detect_boxes(image: Image.Image) -> None:
    """Run inference and update the current detections in image pixel coordinates."""
    if not 0 < MODEL_INPUT_SCALE <= 1:
        raise ValueError("MODEL_INPUT_SCALE must be greater than 0 and at most 1.")

    model_size = (
        max(1, round(image.width * MODEL_INPUT_SCALE)),
        max(1, round(image.height * MODEL_INPUT_SCALE)),
    )
    model_image = image.resize(model_size, Image.Resampling.BILINEAR)
    scale_x = image.width / model_image.width
    scale_y = image.height / model_image.height

    result = MODEL.predict(
        source=model_image,
        save=False,
        device=0,
        quantize='fp16',
        classes=[0],
        verbose=False,
    )[0]
    boxes = result.boxes

    current_detections[:] = [
        Detection(
            x1 * scale_x,
            y1 * scale_y,
            x2 * scale_x,
            y2 * scale_y,
            f"{result.names[int(class_id)]} {confidence:.0%}",
        )
        for (x1, y1, x2, y2), class_id, confidence in zip(
            boxes.xyxy.cpu().tolist(),
            boxes.cls.cpu().tolist(),
            boxes.conf.cpu().tolist(),
        )
    ]

def get_current_detections():
    return current_detections

def annotate_image(
    image: Image.Image,
    detections: list[Detection],
    max_size: tuple[int, int],
    fps_text: str,
) -> Image.Image:
    """Draw boxes and labels, then fit the screenshot inside the preview area."""
    scale = min(max_size[0] / image.width, max_size[1] / image.height)
    preview_size = (
        max(1, round(image.width * scale)),
        max(1, round(image.height * scale)),
    )
    preview = image.resize(preview_size, Image.Resampling.BILINEAR)
    drawing = ImageDraw.Draw(preview)
    font = ImageFont.load_default(size=max(12, round(16 * scale)))
    line_width = max(2, round(3 * scale))

    for detection in detections:
        u1, v1, u2, v2 = (
            detection.x1 / image.width,
            detection.y1 / image.height,
            detection.x2 / image.width,
            detection.y2 / image.height,
        )
        x1, y1, x2, y2 = (
            round(u1 * preview.width),
            round(v1 * preview.height),
            round(u2 * preview.width),
            round(v2 * preview.height),
        )
        drawing.rectangle((x1, y1, x2, y2), outline="lime", width=line_width)
        drawing.text(
            (x1 + 3, max(0, y1 - font.size - 4)),
            detection.label,
            fill="lime",
            font=font,
        )

    padding = max(6, round(8 * scale))
    text_box = drawing.textbbox((0, 0), fps_text, font=font)
    text_width = text_box[2] - text_box[0]
    text_height = text_box[3] - text_box[1]
    drawing.rectangle(
        (padding, padding, padding * 2 + text_width, padding * 2 + text_height),
        fill="black",
    )
    drawing.text(
        (padding * 1.5, padding),
        fps_text,
        fill="yellow",
        font=font,
    )

    return preview

def main() -> None:
    window = tk.Tk()
    window.title(PREVIEW_TITLE)
    width = min(MAX_PREVIEW_SIZE[0], window.winfo_screenwidth() - 80)
    height = min(MAX_PREVIEW_SIZE[1], window.winfo_screenheight() - 120)
    window.geometry(f"{width}x{height}")
    preview_frame = tk.Frame(window)
    preview_frame.pack(fill="both", expand=True)
    preview = tk.Label(preview_frame, text="Waiting for capture window...")
    preview.pack(fill="both", expand=True)
    diagnostics = tk.Label(
        window,
        text="Capture: -- | Inference: -- | Preview update: --",
        anchor="w",
    )
    diagnostics.pack(side="bottom", fill="x")
    last_frame_start: float | None = None
    smoothed_fps: float | None = None

    def update_preview() -> None:
        nonlocal last_frame_start, smoothed_fps

        capture_start = time.perf_counter()
        bounds = image_grabber.get_cs2_client_bounds()
        if bounds is None:
            preview.configure(image="", text="Waiting for capture window...")
            preview.image = None
            diagnostics.configure(text="Waiting for capture window...")
            window.after(WINDOW_CHECK_MS, update_preview)
            return

        image = image_grabber.get_cs2_screenshot(bounds=bounds)
        capture_ms = (time.perf_counter() - capture_start) * 1000

        inference_start = time.perf_counter()
        detect_boxes(image)
        inference_ms = (time.perf_counter() - inference_start) * 1000

        available_size = (
            max(1, preview.winfo_width()),
            max(1, preview.winfo_height()),
        )

        frame_start = time.perf_counter()
        if last_frame_start is None:
            fps_text = "FPS: -- | Frame: --"
        else:
            frame_seconds = frame_start - last_frame_start
            if frame_seconds > 0:
                current_fps = 1.0 / frame_seconds
                smoothed_fps = (
                    current_fps
                    if smoothed_fps is None
                    else smoothed_fps * 0.8 + current_fps * 0.2
                )
                fps_text = f"FPS: {smoothed_fps:.1f} | Frame: {frame_seconds * 1000:.1f} ms"
            else:
                fps_text = "FPS: -- | Frame: --"

        rendered_image = annotate_image(
            image,
            current_detections,
            available_size,
            fps_text,
        )
        photo = ImageTk.PhotoImage(rendered_image)
        preview.configure(image=photo, text="")
        preview.image = photo
        preview_update_ms = (time.perf_counter() - frame_start) * 1000
        diagnostics.configure(
            text=(
                f"Capture: {capture_ms:.1f} ms | "
                f"Inference: {inference_ms:.1f} ms | "
                f"Preview update: {preview_update_ms:.1f} ms"
            )
        )
        last_frame_start = frame_start
        window.after(PREVIEW_REFRESH_MS, update_preview)

    window.after(0, update_preview)
    window.mainloop()




if __name__ == "__main__":
    main()