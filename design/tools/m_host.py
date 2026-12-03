from kit2 import *
from reg import add
from finance import pct, HOST_FEE_BPS


def pct_cents(c):
    return pct(c, HOST_FEE_BPS)

B, B2, B3 = BOOKINGS["PK-1042"], BOOKINGS["PK-1057"], BOOKINGS["PK-1063"]
NAVP = ("host", "Properties")
NAVE = ("host", "Earnings")

PROPS = [("Modern 3BR with home gym", "Summerlin", "Live", "living", "Booked Feb 1 to May 31"),
         ("Quiet 2BR townhome", "Henderson", "Live", "townhome", "Booked Mar 10 to Jul 24"),
         ("Desert modern 2BR", "Henderson", "Under review", "exterior", "Waiting on 2 photos")]

add("Portfolio", "Property portfolio", screen("Properties", [
    topbar("Your properties", right=f'<a href="ListingEditor.dc.html" aria-label="Add property" style="width: 44px; height: 44px; border-radius: 12px; background: var(--pk-accent); color: var(--pk-on-accent); display: flex; align-items: center; justify-content: center">{icon("plus", 20)}</a>'),
    grid([stat("3", "Properties"), stat("2", "Booked now", "success"), stat("1", "In review", "warning")], 3),
    items([{"title": t, "sub": f"{a} · {sub}", "right": status(s), "href": "PropertyDashboard" if i == 0 else ("ListingApprovalStatus" if s == "Under review" else "PropertyDashboard"), "lead": thumb(k)} for i, (t, a, s, k, sub) in enumerate(PROPS)]),
    button("Performance overview", "HostPerformance", "secondary", "chart"),
], nav=NAVP), "host", "Host", "All of a host's properties with status at a glance.", "P0",
    data="Host properties and status", states="Empty (first property CTA), loading", perm="Property owner")

add("HostPerformance", "Property performance overview", screen("Performance", [
    topbar("Performance", back="Portfolio"),
    card(f'<div style="display: flex; flex-direction: column; gap: 10px"><span style="font-size: 13px; color: var(--pk-muted)">Expected payouts, 2027 bookings</span>'
         f'<span style="font: 800 30px Outfit, Inter, sans-serif">{money(B.payout_total + B2.payout_total, True)}</span>'
         f'{bars([B.first.payout, B.first.payout + B2.first.payout, B.first.payout + B2.first.payout, B.first.payout + B2.first.payout, B.first.payout + B2.first.payout, B2.first.payout, B2.final_partial.payout], ["Feb", "Mar", "Apr", "May", "Jun", "Jul", "Jul*"], 120, None, lambda v: "${:,.0f}".format(v / 100))}'
         f'<span style="font-size: 11px; color: var(--pk-muted)">*Final partial period, Jul 10 to Jul 24</span></div>', pad="16px"),
    grid([stat("100%", "Booked nights, Feb to May", "success"), stat("4 h", "Avg response time"), stat("4.9", "Avg rating", None, "HostReviews"), stat("0", "Open claims")]),
], nav=NAVP), "host", "Host", "Earnings by month and key performance numbers across properties.", "P1",
    data="Payout schedule, occupancy, response time, ratings", states="Empty (no bookings yet)", perm="Property owner")

add("PropertyDashboard", "Individual property dashboard", screen("Property", [
    topbar(B.home, back="Portfolio"),
    art("living", 140, 16, "12 photos"),
    hstack([status("Live"), verified_badge(True, "Ownership verified")]),
    grid([stat(money(B.payout_total), "Expected payout", "success", "PayoutDetail"), stat("Marcus J.", "Current tenant", None, "CurrentTenants"),
          stat("May 31", "Next departure", None, "UpcomingDepartures"), stat(money(B.monthly), "Monthly price", None, "PricingManagement")]),
    items([{"title": "Availability", "sub": "Free from Jun 1", "href": "AvailabilityCal", "lead": iconbox("calendar")},
           {"title": "Photos", "sub": "12 photos", "href": "PhotoManager", "lead": iconbox("camera")},
           {"title": "Listing status", "sub": "Live · visible to verified players", "href": "ListingStatus", "lead": iconbox("eye")}]),
], nav=NAVP), "host", "Host", "Everything about one property: status, money, tenant, availability.", "P0",
    data="Property, bookings, payouts, availability", states="Loading", perm="Property owner")

LS, LSC = segtabs("ls", ["Live", "Paused", "Unlisted"])
lsh, lshc = sheet("lsc", "Pause this listing?", p("It disappears from search. Current and confirmed bookings are not affected.", 14), "Pause listing", "PropertyDashboard")
add("ListingStatus", "Listing status management", screen("Listing status", [
    topbar("Listing status", back="PropertyDashboard"), LS,
    panel("ls", 0, banner("Live", "Verified players can find and request this home.", "success", "eye")),
    panel("ls", 1, banner("Paused", "Hidden from search. Existing bookings continue.", "warning", "clock")),
    panel("ls", 2, banner("Unlisted", "Only people with a secure share link can see it.", "accent", "lock")),
    rows([("Approval", status("Approved")), ("Last reviewed", "Oct 30, 2026 by ProKribs"), ("Visible to", "Verified players only")]),
    footer(open_btn("lsc", "Save status")),
], overlay=lsh, controls=[LSC, lshc]), "host", "Host", "Switch a listing between live, paused and unlisted with confirmation.", "P1",
    data="Listing status", states="Confirmation required, error", perm="Property owner")

cal, calc = calendar("June 2027", 2, 30, "av", blocked=(14, 15, 16), default=0)
add("AvailabilityCal", "Property availability calendar", screen("Availability", [
    topbar("Availability", back="PropertyDashboard"),
    hstack([pill("Booked", "accent"), pill("Blocked", "muted"), pill("Open", "success")]),
    cal,
    p("Tap a date to see options. Minimum stay is always 31 nights.", 13),
    hstack([button("Block dates", "BlockDates", "secondary"), button("Edit rules", "EditAvailability", "secondary")]),
], controls=[calc]), "host", "Host", "Month view of booked, blocked and open nights.", "P0",
    data="Availability by night", states="Loading month", perm="Property owner")

add("BlockDates", "Block unavailable dates", screen("Block dates", [
    topbar("Block dates", back="AvailabilityCal"),
    grid([field("From", "Jun 14"), field("To", "Jun 16")]),
    select("Reason (only you see this)", ["Personal use", "Repairs", "Cleaning", "Other"]),
    banner("Heads up", "Blocking short gaps can make the home unbookable for 31 night stays around them.", "warning", "alert"),
    footer(button("Block 3 nights", "AvailabilityCal")),
]), "host", "Host", "Block specific nights for personal use or repairs.", "P1",
    data="Date range, reason", states="Conflict with a booking (error)", perm="Property owner")

add("EditAvailability", "Edit availability", screen("Availability rules", [
    topbar("Availability rules", back="AvailabilityCal"),
    rows([("Minimum stay", "31 nights", {"sub": "Required by ProKribs"}), ("Maximum stay", "12 months"), ("Advance notice", "7 days"),
          ("Available from", "Jun 1, 2027"), ("Accept requests automatically", toggle(False))]),
    p("Instant booking is a future option and isn't decided yet.", 13),
    footer(button("Save rules", "AvailabilityCal")),
]), "host", "Host", "Set stay length, notice and availability window.", "P1",
    data="Availability rules", states="Saved, validation", perm="Property owner")

add("HostReservations", "Upcoming reservations", screen("Reservations", [
    topbar("Reservations", back="HostHome"),
    items([{"title": "Tyler W. · Henderson 2BR", "sub": f"{B2.dates} · first payout {money(B2.first.payout)}", "right": status("Confirmed"), "href": "HostBookingFinance", "lead": avatar("TW")},
           {"title": "Devin A. · Lake view 4BR", "sub": f"{B3.dates} · co-host Chris P.", "right": status("Confirmed"), "href": "HostBookingFinance", "lead": avatar("DA")},
           {"title": "Kai R. · Desert modern 2BR", "sub": "Request · respond in 20h", "right": status("Pending"), "href": "HostRequest", "lead": avatar("KR")}]),
], nav=("host", "Today")), "host", "Host", "Upcoming confirmed and requested stays.", "P0",
    data="Bookings for host's properties", states="Empty", perm="Property owner")

add("HostBookingFinance", "Booking financials (host)", screen("Booking money", [
    topbar(f"{B2.id} · Tyler W.", back="HostReservations"),
    finsummary("PK-1057", "host", "Host payout summary", ("Expected payout",)),
    rows([("Total stay cost to athlete", money(B2.total_stay, True)), ("Guest fee (paid by athlete)", money(B2.guest_fee_total, True)), ("Deposit held by ProKribs", money(DEPOSIT))]),
    p("Every number here matches what the athlete, team and admin see for this booking.", 12),
]), "host", "Host", "Total booking value, first payment, host fees and expected payout for one booking.", "P0",
    data="Booking finance from central model", states="Loading", perm="Property owner")

add("CurrentTenants", "Current tenants", screen("Current tenants", [
    topbar("Current tenants", back="Portfolio"),
    items([{"title": "Marcus J.", "sub": f"Summerlin 3BR · day 41 of 120", "right": verified_badge(True), "href": "HostTenant", "lead": avatar("MJ")}]),
    p("Full names and contact details show only for confirmed stays.", 13),
], nav=NAVP), "host", "Host", "Who is living in each property right now.", "P1",
    data="Active bookings", states="Empty", perm="Property owner")

add("HostTenant", "Tenant details (host)", screen("Tenant", [
    topbar("Marcus Johnson", back="CurrentTenants"),
    hstack([avatar("MJ", 56), f'<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-weight: 600; font-size: 16px">Marcus Johnson</span>{verified_badge(True, "ID and status verified")}</div>']),
    rows([("Stay", B.dates), ("Guests", "2 adults, 1 dog"), ("Standing", "0 of 2 strikes", {"tone": "success"}), ("Rent", "Autopay on", {"tone": "success"})]),
    hstack([button("Message", "Conversations", "secondary", "chat"), button("Report issue", "ReportUser", "secondary", "flag")]),
]), "host", "Host", "A confirmed tenant's verification and stay status.", "P1",
    data="Tenant profile (limited)", states="", perm="Host of an active booking")

add("UpcomingDepartures", "Upcoming departures", screen("Departures", [
    topbar("Departures", back="HostHome"),
    items([{"title": "Devin A. · Lake view 4BR", "sub": "Apr 30 · move-out checklist due 11 AM", "right": status("Upcoming"), "href": "HostTenant", "lead": avatar("DA")},
           {"title": "Marcus J. · Summerlin 3BR", "sub": "May 31 · extension requested", "right": status("Requested"), "href": "LeaseAmendment", "lead": avatar("MJ")}]),
    banner("After each move-out", "You have 7 days to review photos and file any damage claim.", "accent", "clock"),
], nav=("host", "Today")), "host", "Host", "Who is leaving soon and what the host needs to do.", "P1",
    data="Upcoming move-outs", states="Empty", perm="Property owner")

add("PricingManagement", "Property pricing management", screen("Pricing", [
    topbar("Pricing", back="PropertyDashboard"),
    field("Monthly price", "$6,000"),
    rows([("Host fee (10%)", money(-pct_cents(600000))), ("You receive per month", money(600000 - pct_cents(600000))), ("Player pays per month", money(660000), {"sub": "Rent plus 10% guest fee"})]),
    rows([("Weekly discount", "Not offered"), ("Playoff extension price", "Same as monthly"), ("Partial month pricing", pending())]),
    footer(button("Save price", "PropertyDashboard"), note="Changes apply to new requests only"),
]), "host", "Host", "Set monthly price and see fees and take-home before saving.", "P0",
    data="Price, fee rates", states="Validation, saved", perm="Property owner")

add("ListingPreview", "Listing preview", screen("Preview", [
    topbar("Preview as a player", back="ListingEditor"),
    art("exterior", 170, 16, "Preview"),
    h1("Desert modern 2BR", 24), p("Henderson · 2 bd · 2 ba · up to 3 guests"),
    grid([stat("17 min", "Practice facility"), stat("24 min", "Arena"), stat("15 min", "Airport")], 3),
    banner("This is how verified players see it", "The exact address stays hidden until a booking is confirmed.", "accent", "eye"),
    footer(button("Submit for review", "ListingApprovalStatus")),
]), "host", "Host", "See the listing exactly as a player will.", "P1",
    data="Draft listing", states="Missing required fields", perm="Property owner")

add("ListingApprovalStatus", "Listing approval status", screen("Listing review", [
    topbar("Desert modern 2BR", back="Portfolio"), status("Under review"),
    timeline([("Submitted", "Jan 20", "done"), ("Ownership checked", "Deed matches your ID", "done"), ("Photo review", "In progress", "now"), ("Live", "You'll get a notification", "todo")]),
    p("Most listings are reviewed within the target review time, which is still being set.", 13), pending("Review time pending"),
], nav=NAVP), "host", "Host", "Where a submitted listing is in ProKribs review.", "P0",
    data="Listing review status", states="Under review, approved, needs changes", perm="Property owner")

add("ListingCorrection", "Listing rejection and correction", screen("Changes needed", [
    topbar("Changes needed", back="Portfolio"), status("Needs changes"),
    card(f'<div style="font-size: 14px; line-height: 1.5">"Please add at least 2 more photos, including the kitchen and primary bedroom."</div><div style="font-size: 12px; color: var(--pk-muted); margin-top: 8px">ProKribs review team · Jan 22</div>', pad="16px"),
    items([{"title": "Photos", "sub": "3 of 5 required", "right": status("Needs changes"), "href": "PhotoManager", "lead": iconbox("camera", "warning")},
           {"title": "Ownership", "sub": "Approved", "right": status("Approved"), "lead": iconbox("doc", "success")},
           {"title": "Description", "sub": "Approved", "right": status("Approved"), "lead": iconbox("pen", "success")}]),
    footer(button("Fix photos", "PhotoManager"), button("Resubmit", None, "disabled")),
]), "host", "Host", "Exactly what to fix after a listing is sent back.", "P0",
    data="Review notes per section", states="Rejected, resubmitted", perm="Property owner")

add("PhotoManager", "Property photo management", screen("Photos", [
    topbar("Photos", back="PropertyDashboard"),
    p("Drag to reorder. The first photo is your cover. 5 photos minimum.", 13),
    grid([art(k, 96, 12, lab) for k, lab in [("exterior", "Cover"), ("living", ""), ("kitchen", ""), ("bedroom", ""), ("bath", ""), ("gym", "")]], 3, 8),
    button("Add photos", None, "secondary", "camera"),
    banner("Photo privacy", "Photos are shown only to signed in, verified players. The final rule is pending decision.", "accent", "lock"),
]), "host", "Host", "Add, order and remove listing photos.", "P0",
    data="Photo set", states="Uploading, below minimum", perm="Property owner")

ET, ETC = segtabs("et", ["2027", "2026"])
add("HostEarnings", "Host earnings overview", screen("Earnings", [
    topbar("Earnings"), ET,
    panel("et", 0, card(f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 13px; color: var(--pk-muted)">Expected in 2027</span><span style="font: 800 32px Outfit, Inter, sans-serif">{money(B.payout_total + B2.payout_total, True)}</span>'
                        f'{kv("Paid out", money(B.first.payout))}{kv("Scheduled", money(B.payout_total + B2.payout_total - B.first.payout, True))}{kv("Host fees", money(-(B.host_fee_total + B2.host_fee_total), True))}</div>', pad="16px")),
    panel("et", 1, card(kv("Paid out in 2026", "$17,595") + '<div style="height: 8px"></div>' + kv("Bookings", "1"), pad="16px")),
    items([{"title": "Payout schedule", "sub": "Next: Mar 2 · " + money(B.periods[1].payout), "href": "Payouts", "lead": iconbox("calendar")},
           {"title": "Earnings history", "sub": "Every payout and fee", "href": "EarningsHistory", "lead": iconbox("history")},
           {"title": "Payout account", "sub": "Bank ending 6789", "href": "ConnectPayouts", "lead": iconbox("building")}]),
], nav=NAVE, controls=[ETC]), "host", "Host", "Total, paid and scheduled earnings by year.", "P0",
    data="Payouts and fees", states="Empty", perm="Host")

EH = [("Feb 2 payout", "PK-1042 · period 1", B.first.payout, "Paid"), ("Mar 2 payout", "PK-1042 · period 2", B.periods[1].payout, "Scheduled"),
      ("Mar 11 payout", "PK-1057 · period 1", B2.first.payout, "Scheduled"), ("Jul 11 payout", "PK-1057 · final partial", B2.final_partial.payout, "Upcoming")]
add("EarningsHistory", "Earnings transaction history", screen("Earnings history", [
    topbar("Earnings history", back="HostEarnings"),
    items([{"title": t, "sub": s, "right": f'<span style="font-weight: 600">{money(a, True)}</span>{status(st)}', "href": "PayoutDetail"} for t, s, a, st in EH]),
    p("Each payout is rent minus the 10% host fee.", 13),
], nav=NAVE), "host", "Host", "Every payout and fee line.", "P1",
    data="Payout ledger", states="Empty, loading", perm="Host")

add("PayoutDetail", "Payout details", screen("Payout", [
    topbar("Feb 2 payout", back="EarningsHistory"),
    card(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px">{status("Paid")}<span style="font: 800 36px Outfit, Inter, sans-serif">{money(B.first.payout)}</span><span style="font-size: 13px; color: var(--pk-muted)">To bank ending 6789</span></div>', pad="18px"),
    rows([("Rent collected", money(B.first.rent)), ("Host fee (10%)", money(-B.first.host_fee)), ("Payout", money(B.first.payout)), ("Booking", B.id), ("Released", "24 h after move-in")]),
], nav=NAVE), "host", "Host", "How a single payout was calculated.", "P1",
    data="Payout record", states="", perm="Host")

add("PayoutFailure", "Payout failure", screen("Payout failed", [
    topbar(close="HostEarnings"), hero("alert", "danger"), h1("Your Mar 2 payout didn't go through"),
    p(f"Your bank returned {money(B.periods[1].payout)}. The money is safe with Stripe until you fix your payout account."),
    rows([("Reason from bank", "Account closed"), ("Amount held", money(B.periods[1].payout)), ("Next try", "After you update your account")]),
    footer(button("Update payout account", "ConnectPayouts"), button("Contact support", "SupportNew", "secondary")),
]), "host", "Host", "Payout failed, why, and how to fix it.", "P0",
    data="Payout failure reason", states="Failed, retried", perm="Host")

add("HostReviews", "Host review management", screen("Reviews", [
    topbar("Reviews", back="HostPerformance"),
    card(f'<div style="display: flex; align-items: center; gap: 14px"><span style="font: 800 40px Outfit, Inter, sans-serif">4.9</span><div style="display: flex; flex-direction: column; gap: 2px"><span style="font-weight: 600">From 7 stays</span><span style="font-size: 12px; color: var(--pk-muted)">Shown after both sides review</span></div></div>', pad="16px"),
    items([{"title": "Marcus J. · 5 stars", "sub": '"Great gym, fast responses. Commute was easy."', "right": status("Open"), "href": "RespondReview", "lead": avatar("MJ")},
           {"title": "Jordan O. · 4 stars", "sub": '"Quiet street. Wi-Fi was slow at first."', "right": '<span style="font-size: 12px; color: var(--pk-muted)">Replied</span>', "href": "RespondReview", "lead": avatar("JO")}]),
], nav=NAVP), "host", "Host", "All reviews and which ones still need a reply.", "P2",
    data="Reviews", states="Empty", perm="Host")

add("RespondReview", "Respond to a review", screen("Respond", [
    topbar("Reply to Marcus", back="HostReviews"),
    card('<div style="font-size: 14px; line-height: 1.5">"Great gym, fast responses. Commute was easy."</div><div style="font-size: 12px; color: var(--pk-muted); margin-top: 6px">5 stars · Summerlin 3BR</div>', pad="16px"),
    textarea("Your public reply", "Thanks Marcus, good luck this season!", h=100),
    p("Replies are public and follow the Community Standards. You can edit for 48 hours.", 12),
    footer(button("Post reply", "HostReviews")),
]), "host", "Host", "Write a public reply to a review.", "P2",
    data="Review", states="Posted", perm="Host of the reviewed stay")
