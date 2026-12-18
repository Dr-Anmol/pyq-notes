// node render.js in.html out.pdf [previewDir]
// Prints the PDF (297 x 210 mm landscape), then checks every page for content that spills past
// the bottom or right edge, and optionally saves a PNG per page for a visual check.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [inp, out, prev] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle' });
  const bad = await p.evaluate(() => {
    const res = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const r = pg.getBoundingClientRect(), lim = r.bottom - 22, limR = r.right - 30;
      const over = [...pg.querySelectorAll('.body *')].filter(e => {
        const q = e.getBoundingClientRect();
        return q.height > 0 && (q.bottom > lim + 1 || q.right > limR + 1);
      });
      const broken = [...pg.querySelectorAll('img')].filter(im => !im.complete || im.naturalWidth === 0).map(im => im.src.split('/').pop());
      if (over.length) res.push(`page ${i + 1}: overflow (${over[0].tagName.toLowerCase()} "${(over[0].textContent || '').trim().slice(0, 50)}")`);
      if (broken.length) res.push(`page ${i + 1}: broken image ${broken.join(', ')}`);
    });
    return res;
  });
  await p.pdf({ path: out, width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true });
  const n = await p.$$eval('.page', a => a.length);
  if (prev) {
    fs.mkdirSync(prev, { recursive: true });
    for (const f of fs.readdirSync(prev)) if (f.endsWith('.png')) fs.unlinkSync(path.join(prev, f));
    const pages = await p.$$('.page');
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(prev, `p${String(i + 1).padStart(2, '0')}.png`) });
  }
  console.log(`${n} pages -> ${out}`);
  console.log(bad.length ? 'PROBLEMS:\n' + bad.join('\n') : 'Layout check: no overflow, all images loaded');
  await b.close();
  process.exit(bad.length ? 2 : 0);
})();
