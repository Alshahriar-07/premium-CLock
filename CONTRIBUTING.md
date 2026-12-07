# Contributing

Thanks for taking a look at Premium Digital Clock. This is a small, single-purpose skin, so the useful contributions are usually bug reports and narrowly scoped fixes rather than large features.

## Reporting a bug

Open an issue with:

- Rainmeter version and Windows version (`Rainmeter` → `About` shows both).
- The size the clock was at (the `Scale=` value in `@Resources/Variables.inc`).
- What you did, what you expected, what happened.
- Anything from `%APPDATA%\Rainmeter\Rainmeter.log` — Rainmeter logs `ERRO` lines there when a skin fails to parse.

Please do not paste your whole wallpaper or personal screenshots; crop to the clock if a visual is needed.

## Suggesting a change

Open an issue first for anything that changes behaviour or layout. The skin has a deliberate scope:

- two rows, hours above minutes
- 24-hour only, two digits always
- no seconds, colon, date, AM/PM or extra readouts
- transparent background — no panel, card, shadow or border
- the supplied digit artwork is used as-is: no new outline, no recolouring, no stretching

Changes that add features outside that scope will usually be declined, not because they are bad ideas but because the skin is meant to be exactly this.

## Pull requests

1. Fork the repository and branch from `main`.
2. Keep the change focused; one concern per pull request.
3. Match the existing style:
   - INI sections in the order: `[Rainmeter]`, `[Metadata]`, `[Variables]`, measures, meters.
   - Layout numbers live in `@Resources/Variables.inc`, not inline in meters.
   - Anything that changes with `Scale` must reference `#Scale#`; never hardcode a pixel size that should scale.
   - Comments in the INI explain *why* a block exists, not what each bang does.
4. Rebuild what the change affects:

   ```bash
   python tools/build_assets.py   # only if you touched the digit assets
   python tools/package.py        # regenerates release/<version>/PremiumClock.rmskin
   ```

5. Say in the pull request what you actually tested — installed package, in-place refresh, both are useful to know — and what you did not test.

## Testing checklist

There is no test suite; this is a Rainmeter skin. If you run these manually, mention the results in your pull request:

- Install `release/<version>/PremiumClock.rmskin` through the Rainmeter Skin Installer.
- Drag the clock; the position survives a refresh and a Rainmeter restart.
- Scroll up and down; each step is 5%, it stops at 50% and 200%, and the size survives a restart.
- Check a time with two narrow digits (`11:11`) and two wide ones (`00:08`); both rows stay centred and the 4 px gap holds.
- Confirm the clock and the Windows taskbar clock flip minute in the same second.
- Check `About` → `Log` for `ERRO` lines.

## Versioning

`Version=` appears in `PremiumClock.ini` and in `tools/package.py`; bump both together. Packages are written to `release/<version>/`, so an old build is never overwritten in place.

## Code of conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md). Report unacceptable behaviour to the maintainer listed in [AUTHOR.md](AUTHOR.md).

## License

Contributions are accepted under the [MIT License](LICENSE).
