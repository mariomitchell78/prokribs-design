"""Build the V2 design: write generated screens, then the static showcase site.

usage: python3 build_v2.py <repo root> <site out dir>
"""
import html
import importlib
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from reg import S, MODULES  # noqa: E402

MODS = ["m_finance", "m_lease", "m_booking", "m_host", "m_maint", "m_team", "m_admin", "m_comms", "m_reloc", "m_discover", "m_trust", "m_protect", "m_states", "m_demo"]
for m in MODS:
    if (HERE / f"{m}.py").exists():
        importlib.import_module(m)

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
SRC = ROOT / "design" / "src"
TOOLS = ROOT / "tools"

for name, s in S.items():
    (SRC / f"{name}.dc.html").write_text(s["html"])

from existing_meta import EXISTING  # noqa: E402
from wire import SCREENS as WIRE_SCREENS, rules_for  # noqa: E402

screens = []
IMPROVED = json.loads((HERE / "improved.json").read_text()) if (HERE / "improved.json").exists() else {}
for name, m in EXISTING.items():
    ref, _, t = m["title"].partition(" ")
    screens.append(dict(m, name=name, new=False, title=t, v1_ref=ref, improved=IMPROVED.get(name, [])))
for name, s in S.items():
    screens.append({k: v for k, v in s.items() if k != "html"})

names = {s["name"] for s in screens}
bad_wire = [(n, r.get("go")) for n, rs in WIRE_SCREENS.items() for r in rs.values() if n not in names or ("go" in r and r["go"] not in names)]
assert not bad_wire, bad_wire
LOGOS = {"/_blob/2cfa99538905ecb4e6ce2ff6a087981a": "logo-dark.png", "/_blob/fa52c3e041f2a51a5a4ad20dafd9c2fc": "logo-light.png"}
HEAD = """<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="stylesheet" href="frame.css">
<script src="runtime.js"></script>
<script src="frame.js" defer></script>"""

OUT.mkdir(parents=True, exist_ok=True)
links = {}
for s in screens:
    src = (SRC / f'{s["name"]}.dc.html').read_text()
    links[s["name"]] = sorted(set(re.findall(r'href="([A-Za-z0-9_]+)\.dc\.html"', src)) | set(re.findall(r"'([A-Za-z0-9_]+)\.dc\.html'", src)))
    wire_js = '<script>window.PK_WIRE = ' + json.dumps(rules_for(s["name"])) + ';</script>\n'
    src = src.replace('<script src="./support.js"></script>', wire_js + HEAD)
    src = re.sub(r"([A-Za-z0-9_]+)\.dc\.html", r"\1.html", src)
    for blob, local in LOGOS.items():
        src = src.replace(blob, local)
    bar = (f'<div class="pk-bar"><a href="index.html">All screens</a><span>{html.escape(s["title"])}</span>'
           f'<button type="button" class="pk-toggle" onclick="pkSetTheme(pkTheme() === \'Light\' ? \'Dark\' : \'Light\')">Switch theme</button></div>')
    src = src.replace("<body>", "<body>\n" + bar, 1)
    (OUT / f'{s["name"]}.html').write_text(src)

entries = {n: [] for n in names}
for n, ls in links.items():
    for t in ls:
        if t in entries and t != n:
            entries[t].append(n)
for s in screens:
    s["destinations"] = [t for t in links[s["name"]] if t != s["name"]]
    s["entry_points"] = sorted(entries[s["name"]])
    s["broken"] = [t for t in links[s["name"]] if t not in names]

from journeys import JOURNEYS  # noqa: E402
from site_v2 import index_html, journeys_html  # noqa: E402
bad = [(j, n) for j, _, _, st in JOURNEYS for n in st if n not in names]
assert not bad, bad
order = list(MODULES)
screens.sort(key=lambda s: (order.index(s["module"]) if s["module"] in order else 99, s["new"]))
(OUT / "index.html").write_text(index_html(screens, MODULES, JOURNEYS, IMPROVED))
(OUT / "journeys.html").write_text(journeys_html(JOURNEYS, {s["name"]: s["title"] for s in screens}))
(OUT / "manifest.json").write_text(json.dumps({"modules": MODULES, "journeys": JOURNEYS, "screens": screens}, indent=1))
for f in ["runtime.js", "frame.css", "frame.js", "logo-dark.png", "logo-light.png"]:
    shutil.copy(TOOLS / f, OUT / f)
(OUT / ".nojekyll").write_text("")
broken = [(s["name"], s["broken"]) for s in screens if s["broken"]]
print(f"{len(screens)} screens ({sum(1 for s in screens if s['new'])} new). Broken links: {len(broken)}")
for b in broken:
    print("  ", b)
