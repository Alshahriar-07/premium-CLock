/* Premium Digital Clock landing page.
   The clock is drawn from the skin's own digit PNGs, at the skin's own geometry:
   cells 216px tall at 100%, the minute row offset 202px, so the rows overlap by 14px. */

const SRC = (d) => `assets/digits/${d}.png`;
const BASE_W = 375;
const BASE_H = 418;

function paint(clock, hh, mm) {
  const set = (key, ch) => {
    const img = clock.querySelector(`img[data-${key}]`);
    if (img && img.dataset.digit !== ch) {
      img.src = SRC(ch);
      img.dataset.digit = ch;
      img.alt = '';
    }
  };
  set('h0', hh[0]);
  set('h1', hh[1]);
  set('m0', mm[0]);
  set('m1', mm[1]);
}

const pad = (n) => String(n).padStart(2, '0');

/* clocks that follow the visitor's own system time */
function tick() {
  const now = new Date();
  const hh = pad(now.getHours());
  const mm = pad(now.getMinutes());
  document.querySelectorAll('[data-clock]').forEach((clock) => {
    if (clock.dataset.clockStatic) return;
    paint(clock, hh, mm);
  });
}

/* stills: one exact time, so the page shows the layout, not a second clock */
document.querySelectorAll('[data-clock-static]').forEach((clock) => {
  const t = clock.dataset.clockStatic;
  paint(clock, t.slice(0, 2), t.slice(2, 4));
});

tick();
setInterval(tick, 1000);

/* ---- the size control: the same Scale value the wheel writes ------------------- */
const input = document.querySelector('[data-scale-input]');
const live = document.querySelector('[data-clock-live]');

function applyScale(pct) {
  const s = pct / 100;
  if (input) input.value = String(pct);
  document.querySelectorAll('[data-readout]').forEach((el) => {
    el.textContent = pct + '%';
  });
  document.querySelectorAll('[data-dims]').forEach((el) => {
    el.textContent = Math.round(BASE_W * s) + ' × ' + Math.round(BASE_H * s) + ' px';
  });
  if (live) {
    live.style.setProperty('--s', String(s));
    const stage = live.closest('.desk');
    if (stage) stage.style.minHeight = Math.min(BASE_H * s + 96, 640) + 'px';
  }
}

if (input) {
  applyScale(Number(input.value));
  input.addEventListener('input', () => applyScale(Number(input.value)));
}

/* ---- links from .env (build.mjs writes config.js) ------------------------------ */
const conf = window.CLOCK || {};

document.querySelectorAll('[data-download]').forEach((a) => {
  if (conf.download) a.href = conf.download;
  else a.hidden = true;
});
document.querySelectorAll('[data-github]').forEach((a) => {
  if (conf.github) a.href = conf.github;
  else a.hidden = true;
});
