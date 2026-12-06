#!/usr/bin/env python3
"""Draw images with the xAI (Grok) image API (key in XAI_API_KEY). Standard library only.

Usage: grok_image.py --prompt "text" --out panel.png [--n 1] [--model grok-2-image]
With --n above 1 the files are panel-1.png, panel-2.png ... Check the model name in xAI's current docs.
"""
import argparse, base64, json, os, sys, urllib.request, urllib.error

p = argparse.ArgumentParser()
p.add_argument("--prompt", required=True); p.add_argument("--out", required=True)
p.add_argument("--n", type=int, default=1); p.add_argument("--model", default="grok-2-image")
a = p.parse_args()
key = os.environ.get("XAI_API_KEY") or sys.exit("set XAI_API_KEY (console.x.ai)")
req = urllib.request.Request("https://api.x.ai/v1/images/generations",
    json.dumps({"model": a.model, "prompt": a.prompt, "n": a.n, "response_format": "b64_json"}).encode(),
    {"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
try:
    data = json.load(urllib.request.urlopen(req, timeout=180))
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read()[:400].decode('utf8', 'replace')}")
stem, ext = os.path.splitext(a.out)
for i, d in enumerate(data["data"]):
    out = a.out if a.n == 1 else f"{stem}-{i + 1}{ext or '.png'}"
    open(out, "wb").write(base64.b64decode(d["b64_json"]))
    json.dump({"model": a.model, "prompt": a.prompt}, open(out + ".json", "w"), indent=1)
    print(out)
