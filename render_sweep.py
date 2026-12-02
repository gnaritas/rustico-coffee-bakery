#!/usr/bin/env python3
"""render_sweep for Rústico Coffee & Bakery LIVE demo (t_48dfb5af, 2026-12-02).
Forked from capitol-locksmith/render_sweep.py + chai-caafi shots convention.
Desktop 1280x800 + mobile 390x844 (is_mobile, iPhone UA), full-page captures to
shots/v2/, DOM overflow gates per viewport (elements crossing viewport edges),
nav fit check, map iframe count. Exit 1 on any overflow."""
import glob, json, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://rustico-coffee-bakery-demo.up.railway.app"
OUT = os.path.join(HERE, "shots", "v2")
CHROME = "/Applications/Google Chrome.app/Contents/Google Chrome"
if not os.path.exists(CHROME):
    CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
UA_M = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/604.1 "
        "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
os.makedirs(OUT, exist_ok=True)

PAGES = ["/" if os.path.basename(p) == "index.html" else "/" + os.path.basename(p)[:-5]
         for p in sorted(glob.glob(os.path.join(HERE, "public", "*.html")))]
PAGES.append("/nonexistent-xyz")  # live 404 must render too

GATE_JS = """
() => {
  const iw = innerWidth;
  const offenders = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (el.classList && el.classList.contains('skip')) continue; // intentionally offscreen a11y link (visual-verify rule)
    if (r.width === 0 || r.height === 0) continue;
    if (r.right > iw + 2 || r.left < -2) {
      offenders.push(el.tagName + '.' + (el.className && el.className.toString ? el.className.toString().slice(0,30) : '') + ' L' + Math.round(r.left) + ' R' + Math.round(r.right));
      if (offenders.length > 8) break;
    }
  }
  const nav = document.querySelector('nav.top');
  const iframeCount = document.querySelectorAll('iframe').length;
  const maps = [];
  for (const f of document.querySelectorAll('iframe')) {
    const r = f.getBoundingClientRect();
    maps.push(Math.round(r.width) + 'x' + Math.round(r.height));
  }
  return JSON.stringify({
    sw: document.documentElement.scrollWidth, iw,
    navFit: nav ? (nav.scrollWidth <= nav.clientWidth + 2) : null,
    navSw: nav ? nav.scrollWidth : 0, navCw: nav ? nav.clientWidth : 0,
    iframeCount, maps,
    offenders: offenders.slice(0, 8),
  });
}
"""

def main():
    bad = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, executable_path=CHROME, args=["--no-sandbox"])
        for label, viewport, mobile, ua in (
            ("desktop", {"width": 1280, "height": 800}, False, None),
            ("mobile", {"width": 390, "height": 844}, True, UA_M),
        ):
            ctx = b.new_context(viewport=viewport, is_mobile=mobile, user_agent=ua,
                                device_scale_factor=1)
            pg = ctx.new_page()
            for path in PAGES:
                name = path.strip("/").replace("/", "-") or "index"
                try:
                    resp = pg.goto(URL + path, wait_until="networkidle", timeout=45000)
                    status = resp.status if resp else -1
                    pg.wait_for_timeout(900)
                    d = json.loads(pg.evaluate(GATE_JS))
                    pg.screenshot(path=os.path.join(OUT, f"{name}_{label}.png"), full_page=True)
                except Exception as e:
                    d = {"sw": -1, "iw": -1, "navFit": None, "iframeCount": 0, "offenders": [repr(e)[:90]]}
                    status = -1
                ov = [o for o in d["offenders"]]
                ok = (d["sw"] <= d["iw"] + 2 and not ov and (d["navFit"] is not False))
                print(f"{label:7} {path:26} {status} sw={d['sw']} iw={d['iw']} nav={d.get('navSw')}/{d.get('navCw')} fit={d['navFit']} iframes={d['iframeCount']}{(' ' + str(d.get('maps'))) if d.get('maps') else ''} {'OK' if ok else 'DEFECT ' + str(ov)[:140]}")
                small_map = [m for m in d.get("maps", []) if int(m.split("x")[0]) < 200]
                if small_map:
                    bad.append((label, path, ["MAP-CELL-SMALL " + m for m in small_map]))
                if not ok:
                    bad.append((label, path, ov))
            ctx.close()
        b.close()
    if bad:
        print("SWEEP FAIL:", len(bad))
        sys.exit(1)
    print("SWEEP PASS — all pages fit at 1280 and 390")

main()
