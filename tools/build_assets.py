#!/usr/bin/env python3
"""Build normalized digit assets for the Premium Digital Clock Rainmeter skin.

The supplied number-sheet.png places all ten glyphs on two rows of a 1536x1024
sheet, but the glyphs are not on an exact grid, so each one is located by
scanning the empty column gaps inside its row.  Each glyph is cropped to its
ink, scaled with a single uniform factor (aspect ratio preserved), and drawn
onto a transparent cell of the same height so every digit shares the same
baseline.  Cells are cropped tight to each glyph's own width plus a small pad,
which is what keeps the two digits of a clock row 4 px apart.  No pixels inside a glyph are altered or redrawn.

The per-digit PNGs in assets/digits/ were also inspected: each one is a
tight crop of a fixed 307x512 sheet cell, so several of them contain a sliver
of the neighbouring glyph.  The sheet itself is therefore the clean source.
"""

from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SHEET = ROOT / "assets" / "number-sheet.png"
DEST = ROOT / "PremiumClock" / "@Resources" / "Assets"

# Ink height of the reference glyph (the tallest digit, 0) in the sheet.
REF_INK_HEIGHT = 319
TARGET_INK_HEIGHT = 200          # on-screen digit height at 100% scale
SUPERSAMPLE = 2                  # assets are baked at 2x so 200% stays sharp
SIDE_PAD = 2                     # transparent px each side -> 4 px gap between digits
CELL_H = 216                     # digit cell height (shared, so baselines line up)
BASELINE_PAD = 8                 # transparent px below the ink

# Alpha below this value is invisible raster noise in the source sheet.
ALPHA_FLOOR = 20


def find_glyphs(alpha: np.ndarray):
    """Return {digit: (x0, x1, y0, y1)} located from the sheet's own gutters."""
    bands = {"top": (100, 512), "bottom": (512, 1000)}
    # Reading order of the sheet: 1 2 3 4 5 on the top row, 6 7 8 9 0 below.
    order = {"top": [1, 2, 3, 4, 5], "bottom": [6, 7, 8, 9, 0]}

    glyphs = {}
    for band, (y0, y1) in bands.items():
        cols = alpha[y0:y1] > 16
        occupied = cols.any(axis=0)

        runs, start = [], None
        for x, filled in enumerate(occupied):
            if filled and start is None:
                start = x
            elif not filled and start is not None:
                runs.append((start, x))
                start = None
        if start is not None:
            runs.append((start, len(occupied)))
        runs = [r for r in runs if r[1] - r[0] > 20]

        if len(runs) != len(order[band]):
            raise RuntimeError(f"{band}: expected {len(order[band])} glyphs, found {len(runs)}")

        for digit, (x0, x1) in zip(order[band], runs):
            rows = np.where(alpha[y0:y1, x0:x1] > 16)[0]
            glyphs[digit] = (x0, x1, y0 + int(rows.min()), y0 + int(rows.max()) + 1)
    return glyphs


def premultiplied_resize(image: Image.Image, size) -> Image.Image:
    """Lanczos downscale without dark halos around the white outline."""
    arr = np.asarray(image, dtype=np.float32)
    alpha = arr[..., 3:4] / 255.0
    premul = np.concatenate([arr[..., :3] * alpha, arr[..., 3:4]], axis=2)
    premul_img = Image.fromarray(np.clip(premul + 0.5, 0, 255).astype(np.uint8), "RGBA")
    resized = np.asarray(premul_img.resize(size, Image.LANCZOS), dtype=np.float32)
    a = resized[..., 3:4]
    safe = np.where(a > 0, a / 255.0, 1.0)
    out = np.concatenate([resized[..., :3] / safe, a], axis=2)
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), "RGBA")


def main():
    sheet = Image.open(SHEET).convert("RGBA")
    arr = np.asarray(sheet).copy()

    # Drop invisible raster noise so it cannot show up after resampling.
    arr[arr[..., 3] < ALPHA_FLOOR, 3] = 0
    clean = Image.fromarray(arr, "RGBA")

    glyphs = find_glyphs(arr[..., 3])
    target_ink = TARGET_INK_HEIGHT * SUPERSAMPLE
    cell_h = CELL_H * SUPERSAMPLE
    side_pad = SIDE_PAD * SUPERSAMPLE
    baseline_pad = BASELINE_PAD * SUPERSAMPLE
    scale = target_ink / REF_INK_HEIGHT

    print(f"uniform scale {scale:.4f}")
    DEST.mkdir(parents=True, exist_ok=True)

    widths = {}
    for digit in range(10):
        x0, x1, y0, y1 = glyphs[digit]
        glyph = clean.crop((x0, y0, x1, y1))
        w = max(1, round(glyph.width * scale))
        h = max(1, round(glyph.height * scale))
        glyph = premultiplied_resize(glyph, (w, h))

        # Each cell is only as wide as its own ink plus a hairline pad, so the
        # two digits of a row sit 2*SIDE_PAD apart instead of floating inside
        # a wide fixed cell.
        cell_w = w + side_pad * 2
        if h + baseline_pad > cell_h:
            raise RuntimeError(f"digit {digit} does not fit the {cell_h}px cell height")

        cell = Image.new("RGBA", (cell_w, cell_h), (0, 0, 0, 0))
        cell.alpha_composite(glyph, (side_pad, cell_h - baseline_pad - h))
        cell.save(DEST / f"{digit}.png")
        widths[digit] = cell_w

        print(f"  {digit}.png  source {x1 - x0}x{y1 - y0} -> cell {cell_w}x{cell_h}, ink {w}x{h}")

    # Fully transparent 1x1 pixel. The skin stretches it to the current clock
    # size so the skin window keeps a stable, predictable box while digits and
    # row widths change; it draws nothing.
    Image.new("RGBA", (1, 1), (0, 0, 0, 0)).save(DEST / "Frame.png")

    print("widths@2x", widths, "max row", 2 * max(widths.values()))
    print(f"assets -> {DEST}")


if __name__ == "__main__":
    main()
