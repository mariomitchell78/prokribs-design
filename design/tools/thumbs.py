import sys
from pathlib import Path
from PIL import Image
d = Path(sys.argv[1]) / "thumbs"
for png in d.glob("*/*.png"):
    im = Image.open(png).convert("RGB").resize((260, 563), Image.LANCZOS)
    im.save(png.with_suffix(".jpg"), quality=74, optimize=True)
    png.unlink()
print(sum(f.stat().st_size for f in d.glob("*/*.jpg")) // 1024, "KB")
