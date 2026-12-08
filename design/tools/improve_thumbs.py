import re, sys, json
from pathlib import Path
sys.path.insert(0, '/home/claude/prokribs-design/design/tools')
from kit2 import thumb
SRC = Path('/home/claude/prokribs-design/design/src')
imp = json.loads((SRC.parent / 'tools/improved.json').read_text())
pat = re.compile(r'<div style="width: (\d+)px; height: \1px;[^"]*background: var\(--pk-card2\)[^"]*"></div>')
for n, kinds in (("Checkout", ["living"]), ("HostHome", ["living", "townhome"]), ("Saved", ["bedroom"])):
    f = SRC / f"{n}.dc.html"; s = f.read_text(); it = iter(kinds * 3)
    s2 = pat.sub(lambda m: thumb(next(it), int(m.group(1))), s)
    if s2 != s:
        f.write_text(s2); imp.setdefault(n, []).append("Illustrated thumbnails replace empty photo boxes")
(SRC.parent / 'tools/improved.json').write_text(json.dumps(imp, indent=1))
