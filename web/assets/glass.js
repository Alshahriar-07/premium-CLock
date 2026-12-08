// Liquid refraction: bends what is behind the glass near its edges.
// Chromium only; other browsers keep the frosted blur from CSS.
// Shared by every subpage so the glass matches index.html.
(() => {
  if (!(navigator.userAgentData?.brands || []).some(b => b.brand === "Chromium")) return;
  if (matchMedia("(prefers-reduced-transparency: reduce)").matches) return;

  const NS = "http://www.w3.org/2000/svg";
  const defs = document.getElementById("lg-defs");
  if (!defs) return;

  document.querySelectorAll(".glass").forEach((el, i) => {
    const filter = document.createElementNS(NS, "filter");
    const img = document.createElementNS(NS, "feImage");
    const move = document.createElementNS(NS, "feDisplacementMap");
    const set = (node, attrs) => Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));

    set(filter, { id: "lg" + i, filterUnits: "userSpaceOnUse", x: 0, y: 0, "color-interpolation-filters": "sRGB" });
    set(img, { x: 0, y: 0, result: "map", preserveAspectRatio: "none" });
    set(move, { in: "SourceGraphic", in2: "map", scale: 56, xChannelSelector: "R", yChannelSelector: "G" });
    filter.append(img, move);
    defs.append(filter);

    new ResizeObserver(() => {
      const w = el.offsetWidth, h = el.offsetHeight;
      if (!w || !h) return;
      const c = document.createElement("canvas");
      c.width = w;
      c.height = h;
      const g = c.getContext("2d");
      const data = g.createImageData(w, h);
      const r = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, w / 2, h / 2);
      const bevel = Math.min(26, h / 2);

      for (let y = 0; y < h; y++) {
        for (let x = 0; x < w; x++) {
          // distance to the rounded edge and the outward direction there
          const px = x + 0.5 - w / 2, py = y + 0.5 - h / 2;
          const qx = Math.abs(px) - (w / 2 - r), qy = Math.abs(py) - (h / 2 - r);
          let nx = 0, ny = 0, d;
          if (qx > 0 && qy > 0) {
            const l = Math.hypot(qx, qy);
            d = r - l;
            nx = qx / l;
            ny = qy / l;
          } else if (qx > qy) {
            d = r - qx;
            nx = 1;
          } else {
            d = r - qy;
            ny = 1;
          }
          const t = Math.max(0, 1 - Math.max(0, d) / bevel) ** 2;
          const o = (y * w + x) * 4;
          data.data[o] = 128 - nx * Math.sign(px) * t * 127;
          data.data[o + 1] = 128 - ny * Math.sign(py) * t * 127;
          data.data[o + 2] = 128;
          data.data[o + 3] = 255;
        }
      }

      g.putImageData(data, 0, 0);
      set(filter, { width: w, height: h });
      set(img, { width: w, height: h, href: c.toDataURL() });
      el.style.backdropFilter = `url(#lg${i}) blur(${el.matches(".dock") ? 8 : 3}px) saturate(1.8)`;
    }).observe(el);
  });
})();
