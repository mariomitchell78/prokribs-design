"""One-time V2 improvements to the 78 V1 screens. Safe to re-run (each change checks first)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit2 import art, pending, tabbar, map_art, icon, pill  # noqa: E402

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent / "src")
LINK = 'style="color: var(--pk-accent-text); font-weight: 600"'
CHANGED = {}


def edit(name, pairs, note):
    f = SRC / f"{name}.dc.html"
    s = f.read_text()
    o = s
    for a, b in pairs:
        if isinstance(a, re.Pattern):
            s = a.sub(b, s)
        elif a in s:
            s = s.replace(a, b)
    if s != o:
        f.write_text(s)
        CHANGED.setdefault(name, []).append(note)


def nav_wrap(role, active):
    return f'<div style="margin: auto -20px -30px">{tabbar(role, active)}</div>'


# 1. Placeholders replaced with fictional demo data, illustrations or Decision pending pills
edit("AthleteProfile", [(">[League]<", ">Pro football<"), (">[Team]<", ">Las Vegas Sentinels<")], "Fictional league and team instead of placeholders")
for n in ("HostRequest", "TeamHousing", "TeamInvite"):
    edit(n, [("[Team]", "Las Vegas Sentinels")], "Fictional team name instead of placeholder")
edit("Checkout", [("Cancellation: [policy pending decision].", f"Cancellation policy {pending()}"),
                  ("Then $6,600 is charged Mar 1, Apr 1 and May 1.", "Then $6,600 is charged Mar 1, Apr 1 and May 1. Taxes $0 under the 31+ night exemption, to be confirmed per state.")],
     "Pending pill for cancellation policy; taxes line added to match the central finance model")
edit("Contact", [("[Phone number] · 24/7", pending("Phone pending")), (">[support email]<", f">{pending('Email pending')}<"),
                 (">[partners email]<", f">{pending('Email pending')}<"), (">[Business address]<", f">{pending('Address pending')}<"),
                 ("We reply within [response time]. Urgent home issue? Use Help 24/7.", "Reply times are a pending decision. Urgent home issue? Use Urgent home issue in Help.")],
     "Removed invented 24/7 claim; contact details shown as pending")
edit("DepositReturn", [("arrives in [X] business days", "timing depends on your bank")], "Removed unknown business-day count")
edit("Payments", [("Returned within [X] days after move-out", f"Return timing {pending()}"),
                  (">Download receipts<", ">Open payment center<"), ]
     , "Pending pill for deposit timing; links to the new payment center")
edit("Payments", [(re.compile(r'(<a href=")Payments(\.dc\.html"[^>]*>Open payment center)'), r"\1FinOverview\2")], "Payment center link")
edit("EarlyExit", [("[Notice period and any fees, pending business decision].", f"Notice period and fees {pending()}.")], "Pending pill for early exit terms")
edit("FAQ", [("[Terms pending]", "Terms are a pending business decision."), ("returned within [X] days unless", "returned after move-out unless"),
             ("within [X] days of move-out", "within the claim window after move-out (window is a pending decision)")], "Removed bracket placeholders")
edit("LegalDoc", [(">Effective [date]<", f">{pending('Effective date pending')}<"),
                  ("[Legal text pending lawyer review. This screen shows how the documents will look and read in the app.]", "Draft layout only. Final legal text comes from counsel and is not written here."),
                  ("Questions? legal@[domain]", "Questions? Use Contact us in Help.")], "Pending date; no invented legal text or address")
edit("MoreInfoNeeded", [("Usually reviewed within [review time]", "Review time is a pending decision")], "No invented review time")
edit("UnderReview", [(", usually within [review time].", ".")], "No invented review time")
edit("Profile", [("ProKribs [version] · Veteran owned", "ProKribs 1.0 prototype · Veteran owned")], "Version label")
edit("UrgentIssue", [(re.compile(r"<[^<>]*>Average answer time: under 2 minutes</[^<>]*>"), "")], "Removed invented response time guarantee")
edit("Support", [(">Help, 24/7<", ">Help<"), (">A real person, any time<", ">Support hours are a pending decision<")], "Removed invented 24/7 availability")
edit("Trip", [(">Get help 24/7<", ">Get help<")], "Removed invented 24/7 claim")

# Photos and map placeholders become illustrations
PH = '<div style="height: 150px; border-radius: 16px; background: var(--pk-card2); border: 1px solid var(--pk-line); display: flex; align-items: flex-end; padding: 10px; font-size: 11px; color: var(--pk-muted)">[Listing photo]</div>'
home = (SRC / "Home.dc.html").read_text()
if PH in home:
    home = home.replace(PH, art("living", 150, 16), 1).replace(PH, art("townhome", 150, 16), 1)
    (SRC / "Home.dc.html").write_text(home)
    CHANGED.setdefault("Home", []).append("Illustrations replace photo placeholders")
SP = re.compile(r'<div style="width: 112px; height: 112px; flex-shrink: 0; border-radius: 14px; background: var\(--pk-card2\);[^"]*">\[Photo\]</div>')
srch = (SRC / "Search.dc.html").read_text()
if SP.search(srch):
    kinds = iter(["living", "bedroom"])
    srch = SP.sub(lambda m: art(next(kinds), 112, 14, extra="; width: 112px"), srch)
    srch = srch.replace('<div style="position: absolute; left: 12px; top: 10px; font-size: 11px; color: var(--pk-muted)">[Map]</div>', "")
    (SRC / "Search.dc.html").write_text(srch)
    CHANGED.setdefault("Search", []).append("Illustrations replace photo and map placeholders")
edit("Listing", [('<div style="position: absolute; left: 16px; bottom: 16px; font-size: 12px; color: var(--pk-muted)">[Listing photo 1 of 12]</div>',
                  f'<a href="ListingGallery.dc.html" aria-label="All photos" style="position: absolute; inset: 0">{art("living", 290, 0, "1 of 12")}</a>')],
     "Illustration replaces photo placeholder; opens the photo gallery")
edit("Main", [('<div style="font-size: 12px; color: var(--pk-muted)">[Hero photo: furnished living room, evening light]</div>',
               '<div style="position: absolute; inset: 0">' + art("living", 400, 0).replace("height: 400px", "height: 100%") + '</div>'),
              ("display: flex; align-items: flex-end; padding: 20px; min-height: 260px\">", "display: flex; align-items: flex-end; padding: 20px; min-height: 260px; position: relative; overflow: hidden\">")],
     "Illustration replaces hero photo placeholder")
edit("VerifyID", [(">[Camera view]<", f">{icon('faceid', 56, 'var(--pk-accent-text)')}<")], "Camera frame instead of placeholder text")

# 2. Navigation joins V2
for n, act in (("Home", "Home"), ("Search", "Search"), ("Trip", "Trips"), ("Profile", "Profile")):
    f = SRC / f"{n}.dc.html"
    s = f.read_text()
    m = re.search(r'<nav aria-label="Main".*?</nav>', s, re.S)
    new = tabbar("athlete", act)
    if m and m.group(0) != new:
        f.write_text(s.replace(m.group(0), new))
        CHANGED.setdefault(n, []).append("Tab bar now opens My trips and Inbox")
for n, act in (("HostHome", "Today"), ("Payouts", "Earnings")):
    f = SRC / f"{n}.dc.html"
    s = f.read_text()
    m = re.search(r'<nav aria-label="Host".*?</nav>', s, re.S)
    if m:
        f.write_text(s.replace(m.group(0), tabbar("host", act)))
        CHANGED.setdefault(n, []).append("Host tab bar matches V2 (Properties, Inbox, Earnings, Profile)")
edit("Trip", [('href="Inbox.dc.html" style="padding', 'href="Conversations.dc.html" style="padding')], "Inbox link")
edit("TeamHousing", [('<a href="TeamHousing.dc.html" style="margin-top: auto;', '<a href="TeamInviteAthlete.dc.html" style="margin-top: auto;')], "Invite button opens the invite flow")
edit("Notifications", [('<p style="margin: 0; font-size: 12px; line-height: 1.5; color: var(--pk-muted)">Security alerts and payment receipts are always on.</p>',
                        f'<a href="NotificationCenter.dc.html" {LINK}>See all notifications</a><a href="NotificationPrefs.dc.html" {LINK}>Choose channels for each alert</a>')],
     "Links to the new notification center and preferences")
admin = (SRC / "AdminDashboard.dc.html").read_text()
if 'aria-label="Main"' not in admin:
    admin = admin.replace('<div style="margin-top: auto; display: flex; flex-direction: column; gap: 10px"><a href="AdminAudit.dc.html"',
                          '<div style="display: flex; flex-direction: column; gap: 10px"><a href="AdminAudit.dc.html"')
    i = admin.rfind("</div>", 0, admin.find("</x-dc>"))
    admin = admin[:i] + nav_wrap("admin", "Overview") + admin[i:]
    (SRC / "AdminDashboard.dc.html").write_text(admin)
    CHANGED.setdefault("AdminDashboard", []).append("Admin tab bar added (Users, Queues, Money, More)")

if __name__ == "__main__":
    for k, v in CHANGED.items():
        print(k, "·", "; ".join(v))
    print(len(CHANGED), "screens improved")
    import json
    if CHANGED:
        (Path(__file__).parent / "improved.json").write_text(json.dumps(CHANGED, indent=1))
