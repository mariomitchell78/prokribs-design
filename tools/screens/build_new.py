import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from screens_a import S  # noqa: E402
import screens_b  # noqa: F401,E402
import screens_c  # noqa: F401,E402

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
P = OUT / "project"

ROWS = [
    (8708, "8. Sign in and security", ["SignIn", "ForgotPassword", "SignInLocked", "TwoStep", "Devices", "NewSignInAlert", "SecureAccount", "SessionExpired", "NoAccess"]),
    (9952, "9. Onboarding details", ["EmailVerified", "ResumeSignup", "DuplicateAccount", "TeamInvite", "PolicyUpdate", "MoreInfoNeeded"]),
    (11196, "10. Search details", ["Filters", "NoResults", "PhotosLocked", "CheckInDetails"]),
    (12440, "11. Payments", ["AddCard", "RequestDeclined", "RequestExpired", "RentReminder", "PaymentFailed", "DepositReturn"]),
    (13684, "12. Athlete extras", ["EarlyExit", "EarlyExitConfirm", "UrgentIssue", "StrikeNotice", "HouseRules", "MoveOut"]),
    (14928, "13. Host details", ["HostAgreements", "ConnectPayouts", "OwnershipProof", "DeclineReason", "DamageClaim"]),
    (16172, "14. Admin tools", ["AdminDashboard", "AdminAudit", "AdminDecline", "AdminClaim"]),
    (17416, "15. Before launch", ["LegalDoc", "DeleteAccount", "PushPermission", "Offline", "ErrorScreen"]),
]
listed = [n for _, _, ns in ROWS for n in ns]
assert sorted(listed) == sorted(S), set(S) ^ set(listed)

WRAP = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} light</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}}</style>
</helmet>
<div style="width: 390px; height: 844px">
<dc-import name="{stem}" theme="Light" hint-size="390px,844px"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

c = json.loads((P / "canvas.json").read_text())
new_files = []
for y, heading, names in ROWS:
    key = "t" + heading.split(".")[0]
    c["notes"][key] = {"x": 0, "y": y - 300, "text": heading, "kind": "title1", "maxW": len(names) * 470 - 80, "page": "dark"}
    c["notes"][key + "L"] = dict(c["notes"][key], page="light")
    for i, n in enumerate(names):
        title, html = S[n]
        (P / f"{n}.dc.html").write_text(html)
        (P / f"{n}_Light.dc.html").write_text(WRAP.format(title=title, stem=n))
        new_files += [f"{n}.dc.html", f"{n}_Light.dc.html"]
        c["boards"][f"{n}.dc.html"] = {"x": i * 470, "y": y, "w": 390, "h": 844, "title": title, "is_interactive": True, "radius": 36, "page": "dark"}
        c["boards"][f"{n}_Light.dc.html"] = {"x": i * 470, "y": y, "w": 390, "h": 844, "title": title + " (light)", "radius": 36, "page": "light"}
for n in listed:
    c["order"].append(f"{n}.dc.html")
for n in listed:
    c["order"].append(f"{n}_Light.dc.html")
(P / "canvas.json").write_text(json.dumps(c, indent=0))

# ---- links from existing screens into the new ones ----
EDITS = {
    "Main.dc.html": [('<a href="Home.dc.html" style="display: flex; align-items: center; justify-content: center; gap: 8px;', '<a href="SignIn.dc.html" style="display: flex; align-items: center; justify-content: center; gap: 8px;')],
    "Security.dc.html": [('<a href="Security.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 52px; border-bottom: 1px solid var(--pk-divider); color: var(--pk-text)"><span>Change password', '<a href="ForgotPassword.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 52px; border-bottom: 1px solid var(--pk-divider); color: var(--pk-text)"><span>Change password'),
                         ('<a href="Security.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 52px; border-bottom: 1px solid var(--pk-divider); color: var(--pk-text)"><span>Signed in devices', '<a href="Devices.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 52px; border-bottom: 1px solid var(--pk-divider); color: var(--pk-text)"><span>Signed in devices'),
                         ('<a href="Security.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 52px; color: var(--pk-danger)"><span>Delete account', '<a href="DeleteAccount.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 52px; color: var(--pk-danger)"><span>Delete account')],
    "HostRequest.dc.html": [('<a href="HostRequest.dc.html"', '<a href="DeclineReason.dc.html"')],
    "Support.dc.html": [('<a href="Support.dc.html" style="display: flex; align-items: center; gap: 14px; padding: 16px; border-radius: 16px; background: var(--pk-accent)', '<a href="UrgentIssue.dc.html" style="display: flex; align-items: center; gap: 14px; padding: 16px; border-radius: 16px; background: var(--pk-accent)')],
    "Checkout.dc.html": [('<a href="Checkout.dc.html" style="font-size: 13px; font-weight: 600">Change</a>', '<a href="AddCard.dc.html" style="font-size: 13px; font-weight: 600">Change</a>')],
    "Payments.dc.html": [('<a href="Payments.dc.html" style="font-size: 13px; font-weight: 600">Change</a>', '<a href="AddCard.dc.html" style="font-size: 13px; font-weight: 600">Change</a>')],
    "AdminVerify.dc.html": [('<a href="AdminVerify.dc.html"', '<a href="AdminDecline.dc.html"')],
    "Payouts.dc.html": [('<a href="Payouts.dc.html" style="font-size: 13px; font-weight: 600">Edit</a>', '<a href="ConnectPayouts.dc.html" style="font-size: 13px; font-weight: 600">Edit</a>')],
    "VerifyPhone.dc.html": [('<a href="VerifyPhone.dc.html" style="font-size: 13px; font-weight: 600">Resend link</a>', '<a href="EmailVerified.dc.html" style="font-size: 13px; font-weight: 600">Resend link</a>')],
    "Profile.dc.html": [("['Terms and policies', '', 'Agreements.dc.html']", "['Terms and policies', '', 'LegalDoc.dc.html']")],
}
# Support list rows: traded/released and house rules
import re  # noqa: E402
changed = []
for f, pairs in EDITS.items():
    path = P / f
    s = path.read_text()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("EDIT MISS", f, n, old[:70])
            continue
        s = s.replace(old, new)
    if f == "Support.dc.html":
        s2 = re.sub(r'<a href="Support\.dc\.html"([^>]*)>I was traded or released', r'<a href="EarlyExit.dc.html"\1>I was traded or released', s)
        s2 = re.sub(r'<a href="Support\.dc\.html"([^>]*)>House rules and two strike policy', r'<a href="HouseRules.dc.html"\1>House rules and two strike policy', s2)
        if s2 == s:
            print("EDIT MISS Support rows")
        s = s2
    if f == "Search.dc.html":
        pass
    path.write_text(s)
    changed.append(f)
# Search: filters button -> link
sp = P / "Search.dc.html"
s = sp.read_text()
s2 = re.sub(r'<button type="button" aria-label="Filters"([^>]*)>(.*?)</button>', r'<a href="Filters.dc.html" aria-label="Filters"\1>\2</a>', s, count=1, flags=re.S)
print("search filters linked" if s2 != s else "EDIT MISS search filters")
sp.write_text(s2)
changed.append("Search.dc.html")
json.dump({"new": new_files, "changed": changed}, open(OUT / "changes.json", "w"))
print(len(new_files), "new files;", len(changed), "changed")
