"""V2: connect the V1 Listing screen to the new discovery screens. Idempotent."""
import json
from pathlib import Path
SRC = Path(__file__).parent.parent / "src"
f = SRC / "Listing.dc.html"
s = f.read_text()
o = s
s = s.replace('<div style="display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 14px; background: var(--pk-card)">\n<div style="width: 40px; height: 40px; border-radius: 50%; background: var(--pk-fill); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px">DR</div>',
              '<a href="HostProfile.dc.html" style="display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 14px; background: var(--pk-card); color: var(--pk-text)">\n<div style="width: 40px; height: 40px; border-radius: 50%; background: var(--pk-fill); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px">DR</div>')
s = s.replace('<div style="font-size: 12px; color: var(--pk-accent-text)">ID verified · ownership verified</div></div>\n</div>',
              '<div style="font-size: 12px; color: var(--pk-accent-text)">ID verified · ownership verified</div></div>\n</a>')
s = s.replace('<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">\n<div style="padding: 12px 10px;',
              '<a href="CommuteDetails.dc.html" aria-label="Commute details" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; color: var(--pk-text)">\n<div style="padding: 12px 10px;')
s = s.replace('<div style="font-size: 11px; color: var(--pk-muted)">Airport</div></div>\n</div>', '<div style="font-size: 11px; color: var(--pk-muted)">Airport</div></div>\n</a>')
L = ["Amenities", "ListingRules", "PropertyAvailability", "Neighborhood", "ShareListing", "ReportListing"]
T = ["All amenities", "House rules", "Availability", "Neighborhood", "Share", "Report"]
row = '<div style="display: flex; flex-wrap: wrap; gap: 8px">' + "".join(
    f'<a href="{n}.dc.html" style="padding: 8px 12px; border-radius: 999px; border: 1px solid var(--pk-line); color: var(--pk-text); font-size: 13px; font-weight: 500">{t}</a>' for n, t in zip(L, T)) + '</div>'
marker = '<div>Blackout bedrooms</div><div>Home gym</div><div>King beds</div><div>Gated community</div><div>Fast Wi-Fi, desk</div><div>2 car garage</div>\n</div>\n</div>'
if 'href="Amenities.dc.html"' not in s:
    s = s.replace(marker, marker + "\n" + row)
if s != o:
    f.write_text(s)
    p = Path(__file__).parent / "improved.json"
    imp = json.loads(p.read_text())
    imp.setdefault("Listing", []).append("Host, commute and detail links open the new discovery screens")
    p.write_text(json.dumps(imp, indent=1))
    print("Listing linked")
