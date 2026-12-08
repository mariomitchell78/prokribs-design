import sys
from PIL import Image
out, names = sys.argv[1], sys.argv[2].split(',')
d = sys.argv[3]
ims = [Image.open(f'{d}/{n}.png') for n in names]
w, h = ims[0].size; cols = min(7, len(ims)); rows_ = (len(ims) + cols - 1) // cols
s = Image.new('RGB', (cols * (w + 14), rows_ * (h + 14)), (90, 90, 90))
for i, im in enumerate(ims):
    s.paste(im, ((i % cols) * (w + 14), (i // cols) * (h + 14)))
s.resize((s.width * 2 // 5, s.height * 2 // 5)).save(out)
