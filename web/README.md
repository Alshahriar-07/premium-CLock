# Landing page

Static HTML, CSS and JS for `premiumclock-rmskin.vercel.app`. No framework, no build step beyond one small script that turns two environment values into `config.js`.

## Links live in two variables

| Key | What it is | Empty means |
|---|---|---|
| `GLINK` | the GitHub repository | every GitHub link is hidden, so nothing points at a 404 |
| `DLINK` | the `.rmskin` download | the download buttons are hidden |

`.env` holds them locally. On Vercel set the same two keys under **Project → Settings → Environment Variables**, then redeploy.

```bash
node build.mjs      # writes config.js from .env (or the process environment)
```

`config.js` is committed so the page also works when served as plain files.

## Local preview

```bash
node build.mjs
python -m http.server 8000
```

Open <http://localhost:8000/>. Opening `index.html` from the file system works too, but the digits load more reliably over http.

## Files

```
index.html          the page
assets/page.css     clock geometry, the desktop stage, the size control, the footer
assets/page.js      live clock, the 50–200% control, links from config.js
assets/digits/*.png the skin's own digit PNGs (2x), drawn at half size
dl/PremiumClock.rmskin  the package the Download button serves
config.js           generated
favicon.svg         page icon
LICENSE.txt         MIT
```

The clock on the page is not a picture: it reads the visitor's system time and uses the skin's geometry — 216 px cells at 100%, the minute row 202 px down, 2 px of pad per digit side.

## Deploy

1. Push this folder to the repository.
2. Vercel → **Add New Project** → import the repo → set **Root Directory** to `web`.
3. Add `GLINK` and `DLINK` as environment variables (Production and Preview).
4. Deploy. `vercel.json` runs `node build.mjs` before the files are served.

If the download moves to GitHub Releases, point `DLINK` at the release asset and delete `dl/PremiumClock.rmskin`.
