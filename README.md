# Heart Wave & Live Time (Turtle)

A Python `turtle` script that renders an oscillating red heart-shaped wave inside a framed coordinate plot (`x` from `-3` to `3`, `y` from `-2` to `3`), paired with a live `LOVE = ...s` counter and a centered date/time readout.

## Features

- **Heart-wave plot:** Draws a high-frequency oscillating curve defined by $y = |x|^{2/3} + 0.9\sqrt{3.3 - x^2}\sin(\text{freq}\cdot x + \text{phase})$ over the domain where $3.3 - x^2 \ge 0$.
- **Framed axes & ticks:** Renders a white canvas with a centered border, `x`-axis ticks (`-3` to `3`), and `y`-axis ticks (`-2` to `3`).
- **Live time sync:** Updates a top-left `LOVE = <seconds>s` readout, a bottom `YYYY-MM-DD   HH:MM:SS` clock, and a subtle sinusoidal phase drift in real time.
- **Canvas centering:** Configures the underlying `tkinter` canvas scroll region via `center_canvas()` so `(0, 0)` stays centered in an `820x560` window with manual tracer updates (`screen.tracer(0)`).
- **Standard library only:** Uses `math`, `time`, `turtle`, and `datetime` with no third-party packages.

## Requirements

- Python 3.x with `tkinter` / `turtle` support enabled.

## Usage

Save the script as `heart_wave_clock.py` and run:

```bash
python3 heart_wave_clock.py
