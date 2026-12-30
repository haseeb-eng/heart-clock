import math
import time
import turtle
from datetime import datetime

# Data bounds matching the reference plot
X_MIN, X_MAX = -3.0, 3.0
Y_MIN, Y_MAX = -2.0, 3.0

# Frame centered around (0, 0) in turtle screen coordinates
FRAME_HALF_W = 290
FRAME_BOTTOM = -180
FRAME_TOP = 190


def data_to_screen(x, y):
    sx = ((x - X_MIN) / (X_MAX - X_MIN) - 0.5) * (2 * FRAME_HALF_W)
    sy = FRAME_BOTTOM + (y - Y_MIN) / (Y_MAX - Y_MIN) * (FRAME_TOP - FRAME_BOTTOM)
    return sx, sy


def heart_y(x, freq=22.0, phase=0.0):
    """Heart-wave curve: y = |x|^(2/3) + 0.9 * sqrt(3.3 - x^2) * sin(freq * x + phase)."""
    radicand = 3.3 - x * x
    if radicand < 0:
        return None
    return (abs(x) ** (2.0 / 3.0)) + 0.9 * math.sqrt(radicand) * math.sin(freq * x + phase)


def draw_axes_and_frame():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.pencolor("#222222")
    pen.pensize(1.5)

    # Centered plot box
    pen.penup()
    pen.goto(*data_to_screen(X_MIN, Y_MIN))
    pen.pendown()
    for x, y in [
        (X_MAX, Y_MIN),
        (X_MAX, Y_MAX),
        (X_MIN, Y_MAX),
        (X_MIN, Y_MIN),
    ]:
        pen.goto(*data_to_screen(x, y))

    # X ticks (-3 to 3)
    for val in range(-3, 4):
        sx, sy = data_to_screen(val, Y_MIN)
        pen.penup()
        pen.goto(sx, sy)
        pen.pendown()
        pen.goto(sx, sy - 6)
        pen.penup()
        pen.goto(sx, sy - 22)
        pen.write(str(val), align="center", font=("Arial", 10, "normal"))

    # Y ticks (-2 to 3)
    for val in range(-2, 4):
        sx, sy = data_to_screen(X_MIN, val)
        pen.penup()
        pen.goto(sx, sy)
        pen.pendown()
        pen.goto(sx - 6, sy)
        pen.penup()
        pen.goto(sx - 12, sy - 6)
        pen.write(str(val), align="right", font=("Arial", 10, "normal"))


def draw_heart_wave(drawer, phase, freq=22.0, samples=1600):
    drawer.clear()
    drawer.pencolor("#ff1a1a")
    drawer.pensize(1.5)

    x_bound = math.sqrt(3.3)
    pen_down = False

    for i in range(samples + 1):
        x = -x_bound + (2.0 * x_bound) * (i / samples)
        y = heart_y(x, freq=freq, phase=phase)
        if y is None:
            pen_down = False
            continue

        sx, sy = data_to_screen(x, y)
        if not pen_down:
            drawer.penup()
            drawer.goto(sx, sy)
            drawer.pendown()
            pen_down = True
        else:
            drawer.goto(sx, sy)


def draw_time_labels(label_turtle, now):
    label_turtle.clear()

    # Top-left label inside the box
    live_sec = now.second + now.microsecond / 1_000_000
    lx, ly = data_to_screen(-2.78, 2.55)
    label_turtle.penup()
    label_turtle.goto(lx, ly)
    label_turtle.pencolor("#222222")
    label_turtle.write(
        f"LOVE = {live_sec:04.1f}s",
        align="left",
        font=("Arial", 11, "normal"),
    )

    # Centered live clock below the x-axis ticks
    label_turtle.penup()
    label_turtle.goto(0, FRAME_BOTTOM - 52)
    label_turtle.pencolor("#111111")
    label_turtle.write(
        now.strftime("%Y-%m-%d   %H:%M:%S"),
        align="center",
        font=("Arial", 12, "bold"),
    )


def center_canvas(screen, width=820, height=560):
    """Keep turtle's (0, 0) centered in the visible window without scrollbars."""
    canvas = screen.getcanvas()
    half_w, half_h = width // 2, height // 2
    canvas.config(scrollregion=(-half_w, -half_h, half_w, half_h))
    canvas.xview_moveto(0.5)
    canvas.yview_moveto(0.5)


def main():
    win_w, win_h = 820, 560
    screen = turtle.Screen()
    screen.setup(win_w, win_h)
    screen.bgcolor("#ffffff")
    screen.title("Heart Wave & Live Time - Turtle")
    screen.tracer(0)

    center_canvas(screen, win_w, win_h)
    draw_axes_and_frame()

    wave_pen = turtle.Turtle()
    wave_pen.hideturtle()
    wave_pen.speed(0)

    text_pen = turtle.Turtle()
    text_pen.hideturtle()
    text_pen.speed(0)

    try:
        while True:
            now = datetime.now()
            phase = math.sin((now.second + now.microsecond / 1_000_000) * 0.4) * 0.15

            draw_heart_wave(wave_pen, phase=phase, freq=22.0, samples=1600)
            draw_time_labels(text_pen, now)

            screen.update()
            time.sleep(0.05)
    except (turtle.Terminator, KeyboardInterrupt):
        pass


if __name__ == "__main__":
    main()