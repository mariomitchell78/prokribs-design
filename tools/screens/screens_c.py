from kit import *
from screens_a import add

# ---------- Row 13: Host details ----------
add("HostAgreements", "59 Host agreements", page("Host agreements", "\n".join([
    topbar("Before you host", back="SignUp"),
    p("Hosts agree to a few extra things so players can trust every home."),
    card("".join(
        f'<label style="display: flex; align-items: flex-start; gap: 12px; padding: 12px 0; {"border-bottom: 1px solid var(--pk-divider)" if i < 3 else ""}"><input type="checkbox" {"checked" if i < 2 else ""} style="width: 22px; height: 22px; margin: 2px 0 0; accent-color: #268EF1; flex-shrink: 0"><span style="display: flex; flex-direction: column; gap: 3px"><span style="font-size: 14px; font-weight: 600"><a href="LegalDoc.dc.html" style="color: var(--pk-text); text-decoration: underline">{t}</a> <span style="color: var(--pk-danger)">*</span></span><span style="font-size: 12px; line-height: 1.4; color: var(--pk-muted)">{s}</span></span></label>'
        for i, (t, s) in enumerate([("Host Terms", "Listing standards, response times, cancellations"),
                                    ("Stripe Connected Account Agreement", "Stripe handles your payouts and tax forms"),
                                    ("Nondiscrimination policy", "Decisions can never be based on race, religion, disability or other protected traits"),
                                    ("I own this home or have the right to sublease it", "We'll ask for proof before it goes live")]))
    , pad="0 14px"),
    footer(button("Agree to the required items", None, "disabled"), note="We save the version, date and time you agree."),
])))

add("ConnectPayouts", "60 Set up payouts", page("Set up payouts", "\n".join([
    topbar("Get paid", back="HostHome"),
    hero("dollar", "success"),
    h1("Set up payouts with Stripe"),
    p("Takes about 5 minutes. Stripe verifies your identity and bank, and collects your W-9 for tax forms."),
    label("You'll need"),
    bullets(["Your legal name, date of birth and last 4 of your SSN", "Your bank routing and account number", "A photo ID if Stripe asks for one"], "success"),
    banner("Your info stays with Stripe", "ProKribs never sees your bank login or full SSN.", "accent", "lock"),
    footer(button("Continue to Stripe", "Payouts"), note="Payouts arrive 1 to 2 business days after release"),
])))

add("OwnershipProof", "61 Proof of ownership", page("Proof of ownership", "\n".join([
    topbar("Prove you can host", back="ListingEditor"),
    p("Upload one document that shows you own the home or have permission to rent it out."),
    choices([("Deed or property tax bill", "Name must match your ID"), ("Lease plus landlord permission", "Signed letter allowing subletting"),
             ("Property manager agreement", "Shows you manage the home")], 0),
    f'<div style="display: flex; align-items: center; gap: 12px; padding: 14px; border-radius: 14px; background: var(--pk-card); border: 1px solid var(--pk-line)">'
    f'<div style="width: 44px; height: 52px; border-radius: 8px; background: var(--pk-card2); display: flex; align-items: center; justify-content: center; color: var(--pk-muted)">{icon("doc", 22)}</div>'
    f'<div style="flex: 1"><div style="font-size: 14px; font-weight: 600">2026_property_tax.pdf</div><div style="font-size: 12px; color: var(--pk-muted)">1.2 MB · Uploaded</div></div>{pill("Added", "success")}</div>',
    banner("Who sees this", "Only the ProKribs review team. Players never see your documents.", "accent", "lock"),
    footer(button("Save", "ListingEditor")),
])))

add("DeclineReason", "62 Decline with a reason", page("Decline request", "\n".join([
    topbar("Decline request", back="HostRequest"),
    p("Marcus will see your reason. Declines must follow the nondiscrimination policy."),
    label("Reason"),
    choices(["Dates don't work", "Home isn't ready by move-in", "Too many guests or pets for the home", "Something else"], 0),
    textarea("Note to Marcus (optional)", "Sorry, we have family staying in March.", h=80),
    banner("Declines affect your ranking", "Hosts who decline often show lower in search.", "warning", "flag"),
    footer(button("Decline request", "HostHome", "danger"), note="The player's card hold is released right away"),
])))

add("DamageClaim", "63 File a damage claim", page("Damage claim", "\n".join([
    topbar("File a claim", back="Payouts"),
    p("You have until Jun 7 to file. We compare your photos with the player's move-in and move-out checklists."),
    select("What was damaged", ["Furniture", "Walls or floors", "Appliance", "Missing item", "Other"]),
    label("Your photos"),
    photos(2, 1, 84, labels=["Sofa arm", "Close-up"]),
    label("Player's move-out photo"),
    photos(1, 0, 120, 1, ["Living room · May 31, 10:42 AM"]),
    field("Repair cost", "$350"),
    footer(button("Submit claim", "Payouts"), note="Claims up to the $500 deposit are decided within 5 days"),
])))

# ---------- Row 14: Admin tools ----------
add("AdminDashboard", "64 Admin dashboard", page("Admin dashboard", "\n".join([
    topbar("Admin", right=pill("2FA on", "accent")),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">' + "".join(
        f'<a href="{href}.dc.html" style="padding: 14px; border-radius: 16px; background: var(--pk-card); border: 1px solid var(--pk-line); color: var(--pk-text); display: flex; flex-direction: column; gap: 4px"><span style="font: 800 28px Outfit, Inter, sans-serif">{n}</span><span style="font-size: 13px; color: var(--pk-muted)">{t}</span></a>'
        for n, t, href in [("7", "Members to verify", "AdminVerify"), ("3", "Listings to review", "AdminListing"),
                           ("2", "Damage claims", "AdminClaim"), ("1", "Strike appeal", "AdminDecline")]) + '</div>',
    label("Needs attention"),
    rows([("Payment failed: Marcus J.", "2 days", {"tone": "warning", "href": "AdminDashboard"}),
          ("Request expired: Henderson 2BR", "Today", {"tone": "muted", "href": "AdminDashboard"}),
          ("New sign in alert: host account", "1 h", {"tone": "danger", "href": "AdminAudit"})]),
    footer(button("View activity log", "AdminAudit", "secondary")),
])))

add("AdminAudit", "65 Admin activity log", page("Activity log", "\n".join([
    topbar("Activity log", back="AdminDashboard"),
    p("Every admin action is recorded and can't be edited."),
    rows([("Approved member: Marcus Johnson", "10:42", {"sub": "by Terry W.", "icon": "check"}),
          ("Requested changes: Henderson 2BR", "10:15", {"sub": "by Terry W. · Needs 2 more photos", "icon": "flag"}),
          ("Declined member: test account", "9:58", {"sub": "by Rio M. · Duplicate account", "icon": "close"}),
          ("Viewed ID check result", "9:40", {"sub": "by Rio M.", "icon": "shield"}),
          ("Admin sign in with 2FA", "9:31", {"sub": "Rio M. · MacBook Air", "icon": "lock"})]),
    footer(button("Export log", None, "secondary")),
])))

add("AdminDecline", "66 Admin: decline with reason", page("Decline member", "\n".join([
    topbar("Decline member", back="AdminVerify"),
    p("A reason is required. The member sees the message below."),
    choices(["Documents don't match their ID", "Can't confirm playing status", "Duplicate account", "Other"], 1),
    textarea("Message to member", "We couldn't confirm your current roster status. Please upload a team email or contract page that shows your name.", h=110),
    '<label style="display: flex; align-items: center; gap: 10px; font-size: 14px"><input type="checkbox" checked style="width: 20px; height: 20px; accent-color: #268EF1">Let them upload a new document instead of a full decline</label>',
    footer(button("Send", "AdminDashboard"), note="Logged with your name and time"),
])))

add("AdminClaim", "67 Admin: review damage claim", page("Review claim", "\n".join([
    topbar("Damage claim", back="AdminDashboard"),
    rows([("Host", "Dana R."), ("Player", "Marcus J."), ("Amount", "$350 of $500 deposit", {"tone": "warning"})]),
    label("Move-in vs move-out"),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">' + photos(1, 0, 130, 1, ["Move-in · Feb 1"]) + photos(1, 0, 130, 1, ["Move-out · May 31"]) + '</div>',
    p("Host note: Tear on the left sofa arm, not there at move-in.", 14, False),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; margin-top: auto">' + button("Deny claim", "AdminDashboard", "secondary") + button("Approve $350", "AdminDashboard") + '</div>',
])))

# ---------- Row 15: Before launch ----------
add("LegalDoc", "68 Terms of Service", page("Terms of Service", "\n".join([
    topbar("Terms of Service", back="Agreements"),
    '<div style="display: flex; gap: 8px">' + pill("Version 1.0", "muted") + pill("Effective [date]", "muted") + '</div>',
    card("".join(
        f'<a href="LegalDoc.dc.html" style="display: flex; justify-content: space-between; align-items: center; min-height: 44px; {"border-bottom: 1px solid var(--pk-divider); " if i < 5 else ""}color: var(--pk-text); font-size: 14px"><span>{i + 1}. {t}</span>{icon("chev", 16, "var(--pk-muted)")}</a>'
        for i, t in enumerate(["Who can use ProKribs", "Booking and payments", "Fees", "Cancellations", "House rules and strikes", "Privacy and verification"]))),
    h1("1. Who can use ProKribs", 20),
    p("[Legal text pending lawyer review. This screen shows how the documents will look and read in the app.]", 14),
    footer(button("Download PDF", None, "secondary"), note="Questions? legal@[domain]"),
])))

add("DeleteAccount", "69 Delete account", page("Delete account", "\n".join([
    topbar("Delete account", back="Security"),
    hero("trash", "danger"),
    h1("Delete your ProKribs account?"),
    p("This can't be undone."),
    label("What happens"),
    bullets(["Your profile, saved homes and messages are deleted", "Verification results are removed within 30 days",
             "We keep payment records for 7 years because the law requires it"], "danger"),
    banner("You have an active stay", "Finish or cancel your stay before deleting your account.", "warning", "alert"),
    field("Type DELETE to confirm", "", placeholder="DELETE"),
    footer(button("Delete my account", None, "disabled"), button("Download my data first", "Security", "ghost")),
])))

add("PushPermission", "70 Turn on notifications", page("Notifications", "\n".join([
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">',
    hero("bell", "accent", 80),
    h1("Know the moment your host says yes", 26),
    p("Turn on notifications for booking answers, door codes, rent reminders and urgent messages. No spam."),
    '</div>',
    card(f'<div style="display: flex; gap: 12px; align-items: center"><img src="{{{{logo}}}}" alt="" style="width: 80px; height: 20px"><div style="flex: 1; font-size: 13px; line-height: 1.4"><b>Dana accepted your request</b><br><span style="color: var(--pk-muted)">Your Summerlin home is booked for Feb 1</span></div></div>', pad="14px"),
    '<div style="flex: 1"></div>',
    footer(button("Turn on notifications", "Requested"), button("Not now", "Requested", "ghost"), note="Asked right after your first booking request, not on first launch"),
])))

add("Offline", "71 No connection", page("No connection", "\n".join([
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">',
    hero("offline", "muted", 80),
    h1("You're offline", 28),
    p("Check your Wi-Fi or data. Your trip details and door code are saved on this phone, so you can still get in."),
    '</div>',
    rows([("Check-in details", "Saved", {"href": "CheckInDetails", "tone": "success", "icon": "key"})]),
    '<div style="flex: 1"></div>',
    footer(button("Try again", "Home", "secondary", "refresh")),
])))

add("ErrorScreen", "72 Something went wrong", page("Something went wrong", "\n".join([
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">',
    hero("alert", "warning", 80),
    h1("Something went wrong", 28),
    p("That's on us, not you. Nothing was charged and nothing you entered was lost."),
    '</div>',
    '<div style="flex: 1"></div>',
    footer(button("Try again", "Home", "primary", "refresh"), button("Contact support", "Contact", "secondary"), note="Error ID: PK-4827 (share this with support)"),
])))
