from kit2 import *
from reg import add

R, RC = segtabs("role", ["Athlete", "Host", "Team", "Admin"])
GO = {
    0: [("Home", "Home", "Marcus J. · verified athlete"), ("My trips", "MyTrips", "Active stay PK-1042"), ("Payment center", "FinOverview", "Schedule, receipts, refunds"),
        ("Documents", "DocumentCenter", "Agreements and uploads"), ("Relocation", "RelocationDashboard", "Traded to Phoenix")],
    1: [("Today", "HostHome", "Dana R. · verified host"), ("Properties", "Portfolio", "2 properties"), ("Earnings", "HostEarnings", "Payouts and history"),
        ("Maintenance inbox", "HostMaintInbox", "Requests from tenants")],
    2: [("Dashboard", "TeamDashboard", "Jordan Lee · Las Vegas Sentinels"), ("Housing", "TeamAssignments", "Assignments and approvals"), ("Budget", "TeamBudget", "$120,000 season budget")],
    3: [("Overview", "AdminDashboard", "Full admin"), ("Queues", "AdminQueues", "Verification, listings, disputes"), ("Restricted admin", "AdminRestricted", "Support agent view")],
}
add("DemoHub", "Prototype role switcher", screen("Prototype", [
    topbar("Try the prototype"), p("Pick a role to jump in. Every number is fictional demo data and matches across roles."), R,
    *[panel("role", i, items([{"title": t, "sub": s, "href": h, "lead": iconbox(("user", "home", "users", "shield")[i], "accent" if j == 0 else None)} for j, (t, h, s) in enumerate(v)])) for i, v in GO.items()],
    items([{"title": "Screens triggered by events", "sub": "Alerts, failures and system states", "href": "DemoEvents", "lead": iconbox("bell")},
           {"title": "App states gallery", "href": "StatesGallery", "lead": iconbox("grid")}, {"title": "Messaging mode decision", "href": "MessagingPolicy", "lead": iconbox("chat")}]),
], controls=[RC]), "demo", "Product team", "Switch between athlete, host, team and admin views in the prototype.", "P0", scope="Prototype",
    data="", states="", perm="Prototype only")

EV = [("Sign up and sign in", [("Already registered", "DuplicateAccount"), ("Pick up where you left off", "ResumeSignup"), ("Too many attempts", "SignInLocked"), ("More info needed", "MoreInfoNeeded"),
                                ("Team staff invite", "TeamInvite"), ("Turn on notifications", "PushPermission"), ("Account recovery", "AccountRecovery")]),
      ("Booking", [("Request details sent", "RequestDetails"), ("Host accepted", "BookingAccepted"), ("Request declined", "RequestDeclined"), ("Request expired", "RequestExpired"),
                   ("Change dates", "ChangeDates"), ("Disputed booking", "DisputedBooking"), ("Payment failed", "PaymentFailed"), ("Refund request", "RefundRequest"), ("Waiting on signature", "LeasePending")]),
      ("Stay and moves", [("Strike notice", "StrikeNotice"), ("Upcoming season move", "RelocUpcoming"), ("Relocation complete", "RelocCompleted"), ("Photos locked", "PhotosLocked"),
                          ("Recently viewed", "RecentlyViewed"), ("Block someone", "BlockUser"), ("Security activity", "SecurityActivity"), ("Account deleted", "DeletionConfirmed")]),
      ("Host", [("Host agreements", "HostAgreements"), ("Proof of ownership", "OwnershipProof"), ("Listing preview", "ListingPreview"), ("Listing needs changes", "ListingCorrection"), ("Payout failed", "PayoutFailure")]),
      ("Team and admin", [("Departures", "TeamDepartures"), ("Athlete approval", "TeamAthleteApproval"), ("Reassign housing", "TeamReassign"), ("Emergency relocation", "TeamEmergencyReloc"),
                          ("Reject a listing", "AdminPropertyReject"), ("Protection claim (future)", "ProtectClaim")])]
add("DemoEvents", "Event-triggered screens", screen("Event screens", [
    topbar("Event screens", back="DemoHub"), p("These open from alerts, emails or system events in the real app.", 13),
    *[f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 600; letter-spacing: 0.5px; text-transform: uppercase; color: var(--pk-muted)">{g}</span><div style="display: flex; flex-wrap: wrap; gap: 6px">'
      + "".join(f'<a href="{n}.dc.html" style="padding: 7px 11px; border-radius: 999px; border: 1px solid var(--pk-line); color: var(--pk-text); font-size: 12px">{t}</a>' for t, n in xs) + '</div></div>' for g, xs in EV],
], gap=12), "demo", "Product team", "Direct links to screens that a notification or system event opens.", "P1", scope="Prototype", data="", states="", perm="Prototype only")
