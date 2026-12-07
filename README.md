# Premium Digital Clock

A minimal futuristic two-line clock for [Rainmeter](https://www.rainmeter.net): hours on top, minutes below.

```
   22
   39
```

Black digits with a thin white outline on a completely transparent background. Nothing else is drawn — no panel, no card, no shadow, no AM/PM, no seconds, no date.

- **24-hour local Windows time** read through Rainmeter's `Time` measure, so it follows your timezone, daylight saving and time-server sync. No timezone is hardcoded.
- **Scroll to resize** from 50% to 200% in 5% steps, instantly, with the digits staying proportional and centred. The size is saved and survives a restart.
- **Drag to move.** Right-click for the normal Rainmeter menu.
- **No plugin, no Lua, no dependency.** Four image meters and a handful of native measures.

## Requirements

| | |
|---|---|
| Rainmeter | 4.0 or newer |
| Windows | 7 or newer |
| Display | Any; the clock scales 50%–200% |

## Install

1. Download `PremiumClock.rmskin` from the [Releases](../../releases/latest) page.
2. Double-click it. The Rainmeter Skin Installer opens.
3. Click **Install**. The clock appears in the middle of the desktop and is loaded automatically.

If it does not load, right-click the Rainmeter tray icon → **Manage** → `PremiumClock` → double-click `PremiumClock.ini`.

## Usage

| Action | Result |
|---|---|
| Drag | Move the clock; the position is remembered |
| Scroll up / down over the clock | Grow / shrink, 5% per step, 50%–200% |
| Right-click | Rainmeter context menu (Refresh, Unload, Edit, Settings, About…) |

The chosen scale is written to `@Resources/Variables.inc` as `Scale=`, so it persists across a refresh and across Rainmeter restarts. Set `Placed=0` in the same file to have the clock re-centre itself once on the next load.

## How it works

The time comes from two native measures:

```ini
[MeasureHour]
Measure=Time
Format=%H

[MeasureMinute]
Measure=Time
Format=%M
```

Each string is split into tens and units with a regular expression, and each of the four positions is its own image meter that loads the matching PNG, so all 1440 possible times render correctly.

Everything about the size comes from one variable:

```ini
; PremiumClock/@Resources/Variables.inc
Scale=1.00
```

The wheel is handled by two clamped Calc measures — `Round(Min(#Scale# + 0.05, 2.00), 2)` and `Round(Max(#Scale# - 0.05, 0.50), 2)` — whose results are written back to `Variables.inc` and applied to every meter with `!SetVariable` + `!UpdateMeter` + `!Redraw`. Nothing is reloaded, so scaling is immediate.

Each digit meter derives its geometry from the same variable:

```ini
W=([MeasureWidthHT] * #Scale# / 2)
H=(#CellH# * #Scale#)
X=((#BaseW# * #Scale#) - (([MeasureWidthHT] + [MeasureWidthHU]) * #Scale# / 2)) / 2
```

Because width and height are multiplied by the same factor the aspect ratio cannot change, and because each row is centred independently on the shared `BaseW` axis both rows stay aligned at every size.

### Layout at 100%

| | |
|---|---|
| Digit ink height | 200 px, one uniform factor for all ten glyphs |
| Cell height | 216 px, shared baseline |
| Side padding | 2 px per side |
| Gap inside a row | 4 px |
| Minutes row offset | 202 px below the hours row |
| Gap between rows | ~2–5 px clear space under the tallest glyphs; never touching, no outline cropped |
| Skin box | 375 × 418 px |

The PNGs are baked at 2× (432 px cells) and drawn at half size, so the 200% maximum is still rendered from full-resolution artwork instead of upscaled pixels.

### Digit assets

The artwork is the original supplied sprite sheet (`assets/number-sheet.png`, 1536 × 1024, glyphs in reading order `1 2 3 4 5 / 6 7 8 9 0`). The files in `assets/digits/` are fixed 307 × 512 sheet-cell crops and some contain a sliver of the neighbouring glyph, so the ten digits are re-cut from the sheet itself by locating each glyph's ink in the gutters between them. Nothing is stretched, redrawn, recoloured or re-outlined — the black fill and the thin white outline are the artwork's own.

## Project structure

```
PremiumClock/                 the skin (this is what gets installed)
  PremiumClock.ini            measures and meters
  README.txt                  short in-skin notes
  @Resources/
    Variables.inc             Scale, layout numbers, first-run flag
    Assets/0.png … 9.png      one PNG per digit, baked at 2x
    Assets/Frame.png          unused 1x1 transparent placeholder
assets/                       original artwork as supplied
tools/build_assets.py         regenerates @Resources/Assets from the sheet
tools/package.py              builds the .rmskin and the source zip
release/<version>/PremiumClock.rmskin   built package (git-ignored, uploaded to Releases)
output/                       build output (source zip, README copy), git-ignored
```

## Building from source

Python 3.10+ with Pillow and NumPy, for the asset pipeline only — the skin itself needs neither.

```bash
python tools/build_assets.py    # rebuild @Resources/Assets from assets/number-sheet.png
python tools/package.py         # -> release/<version>/PremiumClock.rmskin
```

`tools/package.py` writes the official Skin Installer format by hand: a zip containing `RMSKIN.ini` plus `Skins/PremiumClock/…`, followed by the 16-byte footer `struct { __int64 size; BYTE flags; char key[7]; }` where `size` is the zip length and `key` is `RMSKIN`. Rainmeter's installer validates both.

## Contributing

Bug reports, ideas and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Security issues should follow [SECURITY.md](SECURITY.md) rather than a public issue.

## Author

**Alshahriar Sowan** — see [AUTHOR.md](AUTHOR.md).

## License

[MIT](LICENSE) © 2026 Alshahriar Sowan.
