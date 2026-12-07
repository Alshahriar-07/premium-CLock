#!/usr/bin/env python3
"""Package the Premium Digital Clock skin.

Produces the three deliverables in output/:

  release/<version>/PremiumClock.rmskin
                             official Rainmeter Skin Installer format
                             (zip + root RMSKIN.ini + 16-byte RMSKIN footer)
  PremiumClock_Source.zip    complete editable source
  README.txt                 installation and usage instructions

The .rmskin layout mirrors what Rainmeter's own Skin Packager writes:

  RMSKIN.ini
  Skins/PremiumClock/PremiumClock.ini
  Skins/PremiumClock/@Resources/...

followed by the footer struct written by DialogPackage::CreatePackage()

  struct PackageFooter { __int64 size; BYTE flags; char key[7]; };

where size is the offset of the footer (i.e. the zip length) and
key is "RMSKIN".  Rainmeter's installer validates both before it
installs anything.
"""

import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIN = ROOT / "PremiumClock"
OUT = ROOT / "output"
BUILD = ROOT / ".work" / "package"

NAME = "Premium Digital Clock"
FOLDER = "PremiumClock"
AUTHOR = "Alshahriar Sowan"
VERSION = "1.2.0"
DESCRIPTION = "Minimal futuristic two-line digital clock for Rainmeter."
MIN_RAINMETER = "4.0"
MIN_WINDOWS = "7"

# The installable package goes to release/<version>/ so each build keeps
# its own copy; the source zip and README stay in output/.
RELEASE = ROOT / "release" / VERSION

SKIP_DIRS = {"__pycache__"}
SKIP_SUFFIXES = {".pyc"}


def iter_files(base: Path, prefix: str):
    for path in sorted(base.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix in SKIP_SUFFIXES or path.is_dir():
            continue
        yield path, prefix + path.relative_to(base).as_posix()


def build_rmskin(dest: Path):
    options = "\n".join([
        "[rmskin]",
        f"Name={NAME}",
        f"Author={AUTHOR}",
        f"Version={VERSION}",
        "LoadType=Skin",
        f"Load={FOLDER}\\{FOLDER}.ini",
        f"MinimumRainmeter={MIN_RAINMETER}",
        f"MinimumWindows={MIN_WINDOWS}",
        "",
        "[Variables]",
        f"; {DESCRIPTION}",
        "",
    ])

    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        zf.writestr("RMSKIN.ini", options)
        for path, arc in iter_files(SKIN, f"Skins/{FOLDER}/"):
            zf.writestr(arc, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)

    # Footer: zip length, flags, signature. Written after the archive closes.
    size = dest.stat().st_size
    with dest.open("ab") as f:
        f.write(struct.pack("<qB7s", size, 0, b"RMSKIN"))
    return size


def build_source_zip(dest: Path):
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(ROOT)
            if rel.parts[0] in {"output", "release", "assets", ".work", "tools"}:
                continue
            if any(part in SKIP_DIRS for part in rel.parts):
                continue
            zf.writestr(f"PremiumClock_Source/{rel.as_posix()}", path.read_bytes())

        # The original supplied artwork, kept for future edits.
        for path in sorted((ROOT / "assets").rglob("*")):
            if path.is_file():
                zf.writestr(
                    f"PremiumClock_Source/original-assets/{path.relative_to(ROOT / 'assets').as_posix()}",
                    path.read_bytes(),
                )

        for tool in ("build_assets.py", "package.py"):
            zf.writestr(
                f"PremiumClock_Source/tools/{tool}",
                (ROOT / "tools" / tool).read_bytes(),
            )


def main():
    OUT.mkdir(exist_ok=True)
    RELEASE.mkdir(parents=True, exist_ok=True)
    rmskin = RELEASE / "PremiumClock.rmskin"
    source = OUT / "PremiumClock_Source.zip"

    size = build_rmskin(rmskin)
    print(f"{rmskin.name}: {rmskin.stat().st_size} bytes (zip {size})")

    build_source_zip(source)
    print(f"{source.name}: {source.stat().st_size} bytes")

    (OUT / "README.txt").write_bytes((ROOT / "README.txt").read_bytes())
    print("README.txt")

    with zipfile.ZipFile(rmskin) as zf:
        names = zf.namelist()
    print(f"{len(names)} entries in package:")
    for n in names:
        print("  ", n)


if __name__ == "__main__":
    main()
