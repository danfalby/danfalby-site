#!/usr/bin/env python3
"""Download every Wix-hosted image used by the site into ./images and
rewrite the HTML files to point at the local copies.
Run once from this folder:  python3 download_images.py
Do this BEFORE you cancel Wix, or the images will disappear."""
import glob, os, re, urllib.request

os.makedirs("images", exist_ok=True)
pat = re.compile(r'https://static\.wixstatic\.com/media/([^/"\s]+)/v1/fit/w_(\d+),h_\d+,q_\d+/[^"\s]+')
cache = {}
for path in glob.glob("*.html"):
    text = open(path, encoding="utf-8").read()
    def fix(m):
        url, mid, w = m.group(0), m.group(1), m.group(2)
        name = re.sub(r"[^A-Za-z0-9._-]", "-", mid)
        if not name.lower().endswith((".jpg", ".png")):
            name += ".jpg"
        name = f"{w}-{name}"
        dest = os.path.join("images", name)
        if url not in cache:
            if not os.path.exists(dest):
                print("downloading", name)
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req) as r, open(dest, "wb") as f:
                    f.write(r.read())
            cache[url] = dest
        return cache[url]
    text = pat.sub(fix, text)
    # Instagram icon (plain media URL)
    text = text.replace("https://static.wixstatic.com/media/40898a93cfff4578b1779073137eb1b4.png", "images/instagram.png")
    open(path, "w", encoding="utf-8").write(text)
if not os.path.exists("images/instagram.png"):
    urllib.request.urlretrieve("https://static.wixstatic.com/media/40898a93cfff4578b1779073137eb1b4.png", "images/instagram.png")
print("Done. Images are in ./images and the HTML now uses them.")
