"""Turn full-size screenshots into one sprite strip per module and theme.

usage: python3 thumbs.py <site dir>   (after shoot.js). Order follows manifest.json.
"""
import json
import sys
from pathlib import Path
from PIL import Image

site = Path(sys.argv[1])
d = site / "thumbs"
W, H = 220, 476
man = json.loads((site / "manifest.json").read_text())
mods = {}
for s in man["screens"]:
    mods.setdefault(s["module"], []).append(s["name"])
for theme in ("Dark", "Light"):
    for mod, names in mods.items():
        strip = Image.new("RGB", (W * len(names), H))
        for i, n in enumerate(names):
            strip.paste(Image.open(d / theme / f"{n}.png").convert("RGB").resize((W, H), Image.LANCZOS), (i * W, 0))
        strip.save(d / f"{theme}-{mod}.jpg", quality=68, optimize=True, progressive=True)
    for png in (d / theme).glob("*.png"):
        png.unlink()
    (d / theme).rmdir()
print(sum(f.stat().st_size for f in d.glob("*.jpg")) // 1024, "KB in", len(list(d.glob("*.jpg"))), "sprites")
