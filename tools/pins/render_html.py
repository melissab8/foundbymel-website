"""Render pin designs (HTML, 1000x1500) to JPG.
usage: python3 tools/pins/render_html.py OUTDIR pins/designs/<id>.html [more.html ...]
Each design is a standalone 1000x1500 page. Link ../../tools/pins/fonts.css for the fonts
(run `npm i` in tools/pins first). Fails on missing images and text outside the page."""
import sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
bad = False
with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1000, "height": 1500})
    for f in sys.argv[2:]:
        pg.goto(Path(f).resolve().as_uri()); pg.evaluate("document.fonts.ready")
        issues = pg.evaluate("""() => {
          const r = [];
          for (const i of document.images) if (!i.naturalWidth) r.push('missing image ' + i.src);
          for (const f of document.fonts) if (f.status === 'error') r.push('font failed ' + f.family);
          for (const e of document.querySelectorAll('[data-t]')) {
            const b = e.getBoundingClientRect();
            if (b.left < 30 || b.right > 970 || b.top < 20 || b.bottom > 1480 || e.scrollWidth > e.clientWidth + 2)
              r.push('text near/over the edge: ' + e.textContent.trim().slice(0, 40));
          }
          return r; }""")
        dest = out / (Path(f).stem + ".jpg")
        pg.screenshot(path=str(dest), type="jpeg", quality=92)
        print(dest, "OK" if not issues else issues); bad |= bool(issues)
    b.close()
sys.exit(1 if bad else 0)
