================================================================
  PREMIUM DIGITAL CLOCK  -  Rainmeter skin
  Version 1.2.0
  Author: Alshahriar Sowan
================================================================

A minimal futuristic two-line clock. Hours on top, minutes below:

      22
      39

Black digits with a thin white outline on a completely
transparent background. Nothing else is drawn.


----------------------------------------------------------------
  WHAT IS IN THIS PACKAGE
----------------------------------------------------------------

release/1.2.0/
  PremiumClock.rmskin        Installable Rainmeter skin package.

output/
  PremiumClock_Source.zip    Complete editable source + original artwork.
  README.txt                 This file.

The skin itself, once installed:

  PremiumClock/
    PremiumClock.ini         Skin configuration (measures + meters).
    @Resources/
      Variables.inc          Scale, layout numbers and first-run flag.
      Assets/0.png ... 9.png One PNG per digit (baked at 2x).
    README.txt               Short in-skin notes.


----------------------------------------------------------------
  INSTALLATION
----------------------------------------------------------------

1. Make sure Rainmeter 4.0 or newer is installed
   (https://www.rainmeter.net).

2. Double-click PremiumClock.rmskin.

3. The Rainmeter Skin Installer opens. Click "Install".

4. The clock appears in the middle of your desktop and is
   loaded automatically.

If it does not load automatically, open Rainmeter's Manage
window (right-click the Rainmeter tray icon -> Manage), select
PremiumClock on the left and double-click PremiumClock.ini.

The package is in the official Rainmeter Skin Installer format,
so Windows/Rainmeter will verify it before installing.


----------------------------------------------------------------
  USAGE
----------------------------------------------------------------

MOVE        Click and drag anywhere on the clock.

RESIZE      Scroll the mouse wheel UP over the clock to make it
            bigger, DOWN to make it smaller. Each step is 5%,
            from 50% up to 200%. The clock resizes instantly,
            keeps its proportions, stays centred in its own box
            and stays where you put it. The chosen size is saved
            to @Resources\Variables.inc and survives a refresh or
            a Rainmeter restart.

MENU        Right-click the clock for the standard Rainmeter
            context menu: Refresh skin, Unload skin, Edit skin,
            Skin menu, Settings, About, and so on.

RE-CENTRE   Set Placed=0 in Variables.inc and refresh. The clock
            will move back to the centre of the desktop once and
            then remember where it is.

UNINSTALL   Rainmeter tray icon -> Manage -> select PremiumClock
            -> Unload, then delete the PremiumClock folder from
            your Rainmeter Skins folder.


----------------------------------------------------------------
  HOW THE RESIZE WORKS
----------------------------------------------------------------

One variable drives everything:

    Scale=1.00        (0.50 - 2.00, stored in Variables.inc)

The wheel is handled by two Calc measures that clamp and step the
value, and the action then sets the variable, rewrites it to
Variables.inc and redraws. Nothing is reloaded, so the resize is
immediate:

    [MeasureScaleUp]
    Formula=Round(Min(#Scale# + 0.05, 2.00), 2)

    [MeasureScaleDown]
    Formula=Round(Max(#Scale# - 0.05, 0.50), 2)

Every digit meter derives its size and position from #Scale#:

    W = (digit width  * #Scale# / 2)
    H = (#CellH# * #Scale#)
    X = centred on the #BaseW# axis, keeping the 2 px pad per side

Because width and height are both multiplied by the same Scale,
the PNG aspect ratio never changes and the digits cannot be
stretched. Each row is centred independently on the same axis, so
both rows stay aligned and the 4 px gap between the two digits of
a row stays 4 px at 100% (2 px at 50%, 8 px at 200%).

A 1/255 alpha black meter covers the clock box. It is invisible on
any wallpaper and it keeps the window a stable size while the
digits change width, so the clock never jumps or shifts between
minutes. Scroll with the pointer over a digit.

After each resize the window is nudged back inside the work area,
so growing the clock at the edge of the screen does not push half
of it off the desktop.


----------------------------------------------------------------
  HOW THE TIME WORKS
----------------------------------------------------------------

The clock reads the local Windows system time through Rainmeter's
built-in Time measure:

    [MeasureHour]    Measure=Time    Format=%H
    [MeasureMinute]  Measure=Time    Format=%M

%H is 24-hour hours (00-23) and %M is minutes (00-59). Both are
read from the same clock Windows itself uses, so the skin follows
your system timezone, automatic daylight-saving changes, manual
time changes and time-server synchronisation. No timezone is
hardcoded anywhere in the skin.

The skin updates once per second, so the minute flips within the
same second as the Windows taskbar clock. Seconds are never shown.

Each digit is its own image meter. The hour and minute strings are
split into tens and units with a regular expression, and each meter
loads the matching PNG:

    hours   "23"  ->  tens "2"  units "3"
    minutes "59"  ->  tens "5"  units "9"

Because every digit position is chosen independently, all 24 x 60
= 1440 possible times display correctly, including 00:00, 00:09,
09:05, 10:00 and 23:59. No combined images are needed.


----------------------------------------------------------------
  DIGIT ASSETS AND SPACING
----------------------------------------------------------------

The digits are the supplied custom artwork. The source sprite sheet
(number-sheet.png, 1536x1024) holds the glyphs in reading order
1 2 3 4 5 / 6 7 8 9 0.

The individual files in the original assets/digits/ folder are
fixed 307x512 sheet-cell crops, and several of them include a sliver
of the neighbouring glyph. To avoid shipping those slivers, the ten
digits were re-cut from the sheet itself by finding each glyph's
real ink bounds in the empty gutters between them. No glyph was
stretched, redrawn, recoloured or given an extra outline - the
original black fill and thin white outline are the artwork's own.

Layout at 100%:

    digit ink height      200 px (identical for all ten digits,
                          one uniform scale factor, shared baseline)
    cell height           216 px (16 px tail under the baseline)
    side padding          2 px per side
    gap inside a row      4 px  (two 2 px pads meet)
    minutes row offset    202 px below the hours row
    gap between rows      ~2-9 px of clear space, baseline aligned:
                          the tallest glyphs (0, 8) leave 2-5 px,
                          the short ones (7) leave more. The rows
                          never touch and no outline is ever cropped.
    skin box at 100%      375 x 418 px

Each PNG is cropped to its own ink width, so no digit carries empty
space on its sides; that is what removed the old wide gaps. Because
the ten digits now have different widths, the skin looks the current
digit's width up in a small String measure and centres each row on
the common axis, so both rows stay centred for every one of the
1440 times.

The PNGs are baked at 2x (432 px cells) and the meters render them
at half size, so the maximum 200% scale is still drawn from full
resolution artwork instead of upscaled pixels.

tools/build_assets.py in the source zip reproduces Assets/ from the
original number-sheet.png if you ever need to rebuild it.


----------------------------------------------------------------
  PERFORMANCE
----------------------------------------------------------------

- No plugins, no Lua, no external dependencies.
- Four image meters; a PNG is only reloaded when its digit changes.
- One update per second, which is the minimum needed to keep the
  minute exactly in step with the taskbar clock.
- Fully transparent skin: only the glyph pixels are drawn.


----------------------------------------------------------------
  TROUBLESHOOTING
----------------------------------------------------------------

Clock not visible
    Right-click the Rainmeter tray icon -> Manage -> PremiumClock
    and double-click PremiumClock.ini. Check that the skin is not
    hidden behind a fullscreen window.

Digits look wrong / blank
    Right-click the clock -> "Refresh skin". If it persists, open
    About -> Log from the context menu to see the error.

Time is wrong
    The skin follows Windows. Correct the Windows clock and the
    skin follows within one second. No setting in this skin can
    override the system time.

Too big or too small
    Scroll the wheel over the clock. If you want a different
    starting size, edit Scale= in @Resources\Variables.inc and
    refresh; any value from 0.50 to 2.00 is accepted.

Size is not remembered
    Rainmeter writes the value to @Resources\Variables.inc on
    every scroll step. If the skin folder is read-only (for
    example inside a synchronised or protected folder) the write
    fails; move the skin folder somewhere writable.
