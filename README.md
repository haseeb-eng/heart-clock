# Heart Wave & Live Time (Turtle)

A Python `turtle` and `tkinter` canvas visualization that renders a high-frequency oscillating heart-shaped wave inside a framed coordinate plot (`x` from `-3` to `3`, `y` from `-2` to `3`), paired with a live `LOVE = <seconds>s` readout and a centered `YYYY-MM-DD   HH:MM:SS` clock.

## Overview

- **Mathematical curve:** Plots $y = \vert{}x\vert{}^{2/3} + 0.9\sqrt{3.3 - x^2}\sin(\text{WAVE\_FREQ}\cdot x + \text{phase})$ across the real domain $3.3 - x^2 \ge 0$.
- **Framed viewport:** Draws a centered rectangular border with `x` and `y` tick marks and labels.
- **Smooth canvas rendering:** Generates contiguous coordinate segments and reuses `tkinter` canvas line/text IDs (`canvas.coords` and `canvas.itemconfigure`) instead of clearing and redrawing every frame.
- **Clean lifecycle handling:** Intercepts `WM_DELETE_WINDOW` to stop the loop and close the screen without leaving background threads or unhandled errors.

## Prerequisites & Installation

- **Python:** Python 3.x with `tkinter` / `turtle` support installed.
- **Third-party packages:** None (uses only the Python standard library: `math`, `time`, `turtle`, and `datetime`).

If `tkinter` is missing on Linux, install your distribution's Tk package (for example, `python3-tk` on Debian/Ubuntu) before running the script.

## Project Structure

```text
.
├── main.py      # Heart-wave renderer, viewport centering, HUD, and main loop
└── README.md    # Project documentation
