#!/usr/bin/env python3
"""Draw one image with the Gemini API (key in GEMINI_API_KEY). Standard library only.

Reference images (a character sheet, the previous panel's style) are sent with the prompt, which is
how a character stays on-model across panels.

Usage: gemini_image.py --prompt "text" --out panel.png [--ref sheet.png ...] [--model gemini-2.5-flash-image]
The prompt and model are written to <out>.json. Check the model name in Google's current docs.
"""
import argparse, base64, json, mimetypes, os, sys, urllib.request, urllib.error

p = argparse.ArgumentParser()
p.add_argument("--prompt", required=True); p.add_argument("--out", required=True)
p.add_argument("--ref", action="append", default=[]); p.add_argument("--model", default="gemini-2.5-flash-image")
a = p.parse_args()
key = os.environ.get("GEMINI_API_KEY") or sys.exit("set GEMINI_API_KEY (free key from aistudio.google.com)")
parts = []
for r in a.ref:
    parts.append({"inline_data": {"mime_type": mimetypes.guess_type(r)[0] or "image/png",
                                  "data": base64.b64encode(open(r, "rb").read()).decode()}})
parts.append({"text": a.prompt})
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent",
    json.dumps({"contents": [{"parts": parts}]}).encode(),
    {"Content-Type": "application/json", "x-goog-api-key": key})
try:
    data = json.load(urllib.request.urlopen(req, timeout=180))
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read()[:400].decode('utf8', 'replace')}")
for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
    blob = part.get("inlineData") or part.get("inline_data")
    if blob:
        open(a.out, "wb").write(base64.b64decode(blob["data"]))
        json.dump({"model": a.model, "prompt": a.prompt, "refs": a.ref}, open(a.out + ".json", "w"), indent=1)
        print(a.out); break
else:
    sys.exit("no image in the answer: " + json.dumps(data)[:400])
