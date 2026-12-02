#!/usr/bin/env python3
"""vision battery for rustico-coffee-bakery shots (t_48dfb5af).
OpenRouter threaded image completions — model google/gemini-3-flash-preview
(field-proven 12-01/12-02), fallback anthropic/claude-haiku-5.5.
max_tokens high + reasoning effort low (content=null pitfall). Machine line
VERDICT: CLEAN|MAP-BLANK|DEFECTS required. Results -> shots/vision-results.json"""
import base64, json, os, sys, glob
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = None
for line in open(os.path.expanduser("~/.hermes/.env"), encoding="utf-8"):
    if line.startswith("OPENROUTER_API_KEY="):
        KEY = line.split("=", 1)[1].strip().strip('"').strip("'")
if not KEY:
    sys.exit("no OPENROUTER_API_KEY in ~/.hermes/.env")

SHOTS = sorted(glob.glob(os.path.join(HERE, "shots", "v2", "*.png"))) + [os.path.join(HERE, "public", "og.png")]
GUARDS = ("Guard against sweep artifacts and known non-defects: blank/white Google Maps tile areas inside an iframe rectangle (MAP-BLANK, not DEFECT); "
          "the faint steam/bean decorations behind copy are intentional; dashed menu-row leader lines are intentional; "
          "footer link column left-alignment is the site's design; a deliberately short accent rule under headings is intentional; "
          "1-2px baseline nits, responsive line wrapping, and scrollbar-gutter right-edge whitespace are NOT defects; "
          "on mobile the single-column stacking and wrapped nav row are correct behavior. ")
PROMPT = ("This is a full-page {tag} ({w}px wide) screenshot of a real business website (demo host). " +
          GUARDS +
          "List every REAL visual or layout defect: misaligned columns/grids, text overflowing or clipped, overlapping elements, "
          "broken nav or footer, stretched/cropped illustration, inconsistent widths, garbled characters. "
          "Answer with ONE final line exactly 'VERDICT: CLEAN' or 'VERDICT: MAP-BLANK' or 'VERDICT: DEFECTS' "
          "followed by one short bullet per defect (or nothing if CLEAN/MAP-BLANK).")

def model_body(model, data_url, tag, w):
    return {
        "model": model,
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": PROMPT.format(tag=tag, w=w)},
            {"type": "image_url", "image_url": {"url": data_url}},
        ]}],
        "max_tokens": 1400,
        "reasoning": {"effort": "low"},
    }

def call(shot):
    name = os.path.basename(shot)[:-4]
    tag = "mobile 390px" if "mobile" in name else ("share-card 1200x630" if "og" in name else "desktop 1280px")
    w = 390 if "mobile" in name else 1280
    b64 = base64.b64encode(open(shot, "rb").read()).decode()
    url = "data:image/png;base64," + b64
    last = ""
    for model in ("google/gemini-3-flash-preview", "anthropic/claude-haiku-5.5"):
        for attempt in range(2):
            try:
                req = urllib.request.Request(
                    "https://openrouter.ai/api/v1/chat/completions",
                    data=json.dumps(model_body(model, url, tag, w)).encode(),
                    headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=90) as r:
                    d = json.load(r)
                ch = (d.get("choices") or [{}])[0]
                content = (ch.get("message") or {}).get("content")
                if not content:
                    last = f"{model}: content=null finish={ch.get('finish_reason')}"
                    continue
                verdict = "UNPARSED"
                for line in content.strip().splitlines()[::-1]:
                    if "VERDICT:" in line:
                        verdict = line.strip().split("VERDICT:", 1)[1].strip()
                        break
                return {"shot": name, "model": model, "verdict": verdict, "raw": content.strip()[:700]}
            except Exception as e:
                last = f"{model} err {repr(e)[:80]}"
    return {"shot": name, "verdict": "ERROR", "raw": last}

results = []
with ThreadPoolExecutor(max_workers=5) as ex:
    for res in ex.map(call, SHOTS):
        results.append(res)
        print(res["shot"], "->", res["verdict"], ("| " + res["raw"].split("VERDICT:")[-1].strip()[:220].replace("\n", " / ") if res["verdict"] not in ("CLEAN",) else ""))
out = os.path.join(HERE, "shots", "vision-results.json")
json.dump(results, open(out, "w"), indent=1)
print("saved", out, len(results), "shots")
bad = [r for r in results if r["verdict"] not in ("CLEAN", "MAP-BLANK")]
print("NEEDS-ADJUDICATION:", len(bad), [r["shot"] for r in bad])
