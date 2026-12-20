import json, time, urllib.request
SRC = "/sdcard/Download/OpenStream_Manual_V3/all_world_tv.json"
OUT = "/sdcard/Download/OpenStream_Manual_V3/alive_channels.json"
def alive(u):
    if not u: return False
    try:
        req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=4) as r: return 200 <= r.status < 400
    except Exception: return False
while True:
    try:
        data = json.load(open(SRC, encoding="utf-8"))
        ok = [c for c in data[:200] if alive(c.get("url", ""))]
        json.dump(ok, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("Alive:", len(ok))
    except Exception as e: print("Err:", e)
    time.sleep(1800)
