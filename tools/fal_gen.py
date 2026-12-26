#!/usr/bin/env python3
"""Paid fal.ai generation with a hard spend cap and a per-channel ledger.
The API key is injected by the session's network proxy; it is never read or stored here.
usage:
  fal_gen.py image OUT.png "prompt" [--ref a.png --ref b.png] [--ar 16:9]
  fal_gen.py video OUT.mp4 START.png "prompt"
"""
import argparse, base64, json, pathlib, sys, time, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "episodes/_lab/ai_test/ledger.json"
CAP = 4.00
PRICE = {"image": 0.08, "video": 0.35}

def ledger():
    return json.loads(LEDGER.read_text()) if LEDGER.exists() else {"cap": CAP, "total": 0.0, "items": []}

def post(endpoint, body, timeout=900):
    req = urllib.request.Request("https://fal.run/" + endpoint, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "Authorization": "Key proxy-injected"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

def queue(endpoint, body, timeout=1800):
    """Submit to fal's queue and poll; for jobs longer than the proxy's 5-min request limit."""
    h = {"Content-Type": "application/json", "Authorization": "Key proxy-injected"}
    sub = json.load(urllib.request.urlopen(urllib.request.Request("https://queue.fal.run/" + endpoint, data=json.dumps(body).encode(), headers=h), timeout=120))
    print("queued", sub["request_id"], flush=True); t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(10)
        st = json.load(urllib.request.urlopen(urllib.request.Request(sub["status_url"], headers=h), timeout=60))
        if st.get("status") == "COMPLETED":
            return json.load(urllib.request.urlopen(urllib.request.Request(sub["response_url"], headers=h), timeout=120))
    sys.exit("queue timeout; request_id " + sub["request_id"])

def data_uri(p):
    p = pathlib.Path(p); mt = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["image", "video"]); ap.add_argument("out")
    ap.add_argument("a"); ap.add_argument("b", nargs="?"); ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--ar", default="16:9"); a = ap.parse_args()
    L = ledger(); cost = PRICE[a.kind]
    if L["total"] + cost > CAP + 1e-9:
        sys.exit(f"CAP: total ${L['total']:.2f} + ${cost:.2f} would exceed ${CAP:.2f}; refused")
    t0 = time.time()
    if a.kind == "image":
        prompt = a.a
        if a.ref:
            ep = "fal-ai/nano-banana-2/edit"; body = {"prompt": prompt, "image_urls": [data_uri(r) for r in a.ref], "aspect_ratio": a.ar, "output_format": "png", "num_images": 1}
        else:
            ep = "fal-ai/nano-banana-2"; body = {"prompt": prompt, "aspect_ratio": a.ar, "output_format": "png", "num_images": 1}
        res = post(ep, body); url = res["images"][0]["url"]
    else:
        ep = "fal-ai/kling-video/v2.5-turbo/pro/image-to-video"; prompt = a.b
        res = queue(ep, {"prompt": prompt, "image_url": data_uri(a.a), "duration": "5",
                        "negative_prompt": "blur, distort, low quality, extra fingers, morphing face, text"})
        url = res["video"]["url"]
    urllib.request.urlretrieve(url, a.out)
    L["total"] = round(L["total"] + cost, 2)
    L["items"].append({"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "kind": a.kind, "endpoint": ep, "out": pathlib.Path(a.out).name,
                       "refs": [pathlib.Path(r).name for r in a.ref], "prompt": prompt, "cost": cost, "secs": round(time.time() - t0, 1)})
    LEDGER.write_text(json.dumps(L, indent=1)); print(f"ok {a.out}  ${cost:.2f}  total ${L['total']:.2f}/{CAP:.2f}")

if __name__ == "__main__":
    main()
