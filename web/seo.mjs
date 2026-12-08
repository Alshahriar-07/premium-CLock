// Usage: node seo.mjs https://your-site.vercel.app
// Adds canonical + social URLs to the pages and writes sitemap.xml and robots.txt.
import fs from 'node:fs';
const site = (process.argv[2] || '').replace(/\/+$/, '');
if (!/^https:\/\/[^/\s"<>]+$/.test(site)) { console.error('Give the site address, e.g. node seo.mjs https://example.com'); process.exit(1); }
const pages = { 'index.html': '/', 'credits.html': '/credits.html', 'contact.html': '/contact' };
for (const [file, path] of Object.entries(pages)) {
  let html = fs.readFileSync(file, 'utf8').replace(/<!--seo-url-->[\s\S]*?<!--\/seo-url-->\n/, '');
  let tags = `<link rel="canonical" href="${site}${path}">\n<meta property="og:url" content="${site}${path}">\n`;
  if (file === 'index.html') {
    html = html.replace(/<meta property="og:image" content="[^"]*">/, `<meta property="og:image" content="${site}/share.jpg">`);
  }
  fs.writeFileSync(file, html.replace('</head>', `<!--seo-url-->\n${tags}<!--/seo-url-->\n</head>`));
}
fs.writeFileSync('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${Object.values(pages).map(p => `  <url><loc>${site}${p}</loc></url>`).join('\n')}\n</urlset>\n`);
fs.writeFileSync('robots.txt', `User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: ${site}/sitemap.xml\n`);
console.log('Done: canonical tags, sitemap.xml, robots.txt');
