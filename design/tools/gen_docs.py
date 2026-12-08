"""Generate DESIGN_INVENTORY.md and USER_FLOWS.md from the built manifest.

usage: python3 gen_docs.py <site dir with manifest.json> <docs out dir>
"""
import json
import sys
from collections import Counter
from pathlib import Path

site, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
m = json.loads((site / "manifest.json").read_text())
MOD, SCR, JOUR = m["modules"], m["screens"], m["journeys"]
T = {s["name"]: s["title"] for s in SCR}


def esc(x):
    return str(x).replace("|", "/").replace("\n", " ").strip() or "None"


def names(lst):
    return ", ".join(f"{T.get(n, n)} ({n})" for n in lst) if lst else "None"


n_new = sum(s["new"] for s in SCR)
imp = [s for s in SCR if s.get("improved")]
c = Counter(s["module"] for s in SCR)
L = ["# ProKribs design inventory", "",
     "Generated from design/src by design/tools/gen_docs.py. Do not edit by hand; rebuild instead.", "",
     "## Counts", "",
     f"- Unique functional screens: {len(SCR)} (light and dark are two themes of one screen and are counted once)",
     f"- Original V1 screens: {len(SCR) - n_new}",
     f"- New in V2: {n_new}",
     f"- V1 screens improved in V2: {len(imp)}",
     f"- Modules: {len(c)}",
     f"- End to end journeys: {len(JOUR)}",
     f"- Scope: " + ", ".join(f"{k} {v}" for k, v in Counter(s['scope'] for s in SCR).most_common()),
     f"- Priority: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(s['priority'] for s in SCR).items())), "",
     "Priority key: P0 needed for launch, P1 soon after launch, P2 nice to have, P3 future concept.", "",
     "Scope key: Core is planned product, Future is a proposed feature pending commercial and legal approval, Decision is a screen that exists to help the team make a pending decision, Prototype is a demo tool only.", "",
     "## Modules", "", "| Module | Key | Screens | New |", "| --- | --- | --- | --- |"]
for k, v in MOD.items():
    if c[k]:
        L.append(f"| {v} | {k} | {c[k]} | {sum(1 for s in SCR if s['module'] == k and s['new'])} |")
for k, v in MOD.items():
    ss = [s for s in SCR if s["module"] == k]
    if not ss:
        continue
    L += ["", f"## {v}", ""]
    for s in ss:
        tag = "New in V2" if s["new"] else ("Improved in V2" if s.get("improved") else "Original V1")
        L += [f"### {s['title']} ({s['name']})", "",
              f"- Status: {tag}" + (f" (V1 ref {s['v1_ref']})" if s.get("v1_ref") else ""),
              f"- Role: {esc(s['role'])}",
              f"- Purpose: {esc(s['purpose'])}",
              f"- Entry points: {names(s['entry_points'])}",
              f"- Actions and destinations: {names(s['destinations'])}",
              f"- Data: {esc(s.get('data'))}",
              f"- States: {esc(s.get('states'))}",
              f"- Permissions: {esc(s.get('perm'))}",
              f"- Priority: {s['priority']}",
              f"- Scope: {s['scope']}"]
        if s.get("improved"):
            L.append("- V2 changes: " + "; ".join(s["improved"]))
        L.append("")
(out / "DESIGN_INVENTORY.md").write_text("\n".join(L) + "\n")

F = ["# ProKribs user flows", "", "The nine end to end journeys. Each one can be played step by step in journeys.html on the showcase site.", ""]
for j, t, r, st in JOUR:
    F += [f"## {t}", "", f"Roles: {r}", ""]
    F += [f"{i}. {T[n]} ({n})" for i, n in enumerate(st, 1)]
    F.append("")
F += ["## Event entry points", "",
      "Some screens open from a notification, email or system event rather than a tap. In the prototype they are reachable from Event screens (DemoEvents).", ""]
d = next(s for s in SCR if s["name"] == "DemoEvents")
F += [f"- {T[n]} ({n})" for n in d["destinations"] if n != "DemoHub"]
(out / "USER_FLOWS.md").write_text("\n".join(F) + "\n")
print("docs written", len(SCR))
