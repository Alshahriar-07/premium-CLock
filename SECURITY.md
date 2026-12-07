# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 1.2.x | Yes |
| < 1.2 | No — please update |

Only the current release on the Releases page is maintained.

## Reporting a vulnerability

Please **do not** open a public issue for a security problem.

Report it privately through GitHub's *Security* → *Report a vulnerability* tab on this repository, or contact the maintainer listed in [AUTHOR.md](AUTHOR.md) directly.

Include:

- The version (`Version=` in `PremiumClock.ini` and the `release/<version>/` folder).
- Where the problem is — the `.rmskin` package, the INI, or a build script in `tools/`.
- What an attacker could achieve, and the steps to reproduce.

You can expect an acknowledgement within a few days. If the report is valid, a fix and a new `release/<version>/` package will be published, and you will be credited unless you prefer otherwise.

## Scope

Premium Digital Clock is a Rainmeter skin. It has no network access, no plugin, no Lua and no external dependency: it reads the local Windows clock and the PNGs in its own `@Resources` folder, and writes exactly one variable (`Scale`) back to `Variables.inc`.

In scope:

- Malicious or unexpected content in a published `PremiumClock.rmskin` (extra files, a payload in the package footer, a script embedded in the skin folder).
- A skin file that writes outside its own folder, or reads files it has no reason to read.
- A supply-chain problem in `tools/build_assets.py` or `tools/package.py` that would corrupt or poison a published package.

Out of scope:

- Vulnerabilities in Rainmeter itself — report those to the [Rainmeter project](https://github.com/rainmeter/rainmeter).
- The fact that a skin can be visible on your desktop, or that it draws over other windows.
- Anything that requires an attacker to already have write access to your Rainmeter skins folder.

## Verifying a download

The `.rmskin` file is a zip with a 16-byte `RMSKIN` footer. Rainmeter's own installer validates and unpacks it, so installing through the Skin Installer is the safe path — never unpack a `.rmskin` by hand and run files from it.

A release package contains exactly these entries:

```
RMSKIN.ini
Skins/PremiumClock/PremiumClock.ini
Skins/PremiumClock/README.txt
Skins/PremiumClock/@Resources/Variables.inc
Skins/PremiumClock/@Resources/Assets/0.png … 9.png
Skins/PremiumClock/@Resources/Assets/Frame.png
```

If a download contains anything else, treat it as untrusted and report it.
