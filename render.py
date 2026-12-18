#!/usr/bin/env python3
"""Fallback for render.js when Node Playwright isn't available (same output and checks).
python3 render.py in.html out.pdf [previewDir]"""
import os, sys
from playwright.sync_api import sync_playwright

CHECK = """() => { const res = [];
 document.querySelectorAll('.page').forEach((pg, i) => {
  const r = pg.getBoundingClientRect(), lim = r.bottom - 22, limR = r.right - 30;
  const over = [...pg.querySelectorAll('.body *')].filter(e => { const q = e.getBoundingClientRect();
    return q.height > 0 && (q.bottom > lim + 1 || q.right > limR + 1); });
  const broken = [...pg.querySelectorAll('img')].filter(im => !im.complete || im.naturalWidth === 0).map(im => im.src.split('/').pop());
  if (over.length) res.push(`page ${i + 1}: overflow (${over[0].tagName.toLowerCase()} "${(over[0].textContent || '').trim().slice(0, 50)}")`);
  if (broken.length) res.push(`page ${i + 1}: broken image ${broken.join(', ')}`); });
 return res; }"""

def main(inp, out, prev=None):
    with sync_playwright() as pw:
        exe = os.environ.get("CHROMIUM_PATH")
        b = pw.chromium.launch(**({"executable_path": exe} if exe else {}))
        p = b.new_page(viewport={"width": 1123, "height": 794})
        p.goto("file://" + os.path.abspath(inp), wait_until="networkidle")
        bad = p.evaluate(CHECK)
        p.pdf(path=out, width="297mm", height="210mm", print_background=True, prefer_css_page_size=True)
        pages = p.query_selector_all(".page")
        if prev:
            os.makedirs(prev, exist_ok=True)
            for f in os.listdir(prev):
                if f.endswith(".png"): os.remove(os.path.join(prev, f))
            for i, pg in enumerate(pages, 1): pg.screenshot(path=os.path.join(prev, f"p{i:02d}.png"))
        print(f"{len(pages)} pages -> {out}")
        print("PROBLEMS:\n" + "\n".join(bad) if bad else "Layout check: no overflow, all images loaded")
        b.close()
        sys.exit(2 if bad else 0)

if __name__ == "__main__":
    main(*sys.argv[1:4])
