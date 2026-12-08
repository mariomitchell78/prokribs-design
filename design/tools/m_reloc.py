from kit2 import *
from reg import add

B = BOOKINGS["PK-1042"]
NAV = ("athlete", "Trips")
STEPS = ["Reason", "City", "Date", "Home", "Lease", "Submit"]


def step(i):
    return f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; color: var(--pk-muted)">Step {i + 1} of {len(STEPS)} · {STEPS[i]}</span>{progress(round((i + 1) * 100 / len(STEPS)))}</div>'


add("RelocationDashboard", "Relocation dashboard", screen("Relocation", [
    topbar("Relocation", back="Trip"),
    card(f'<div style="display: flex; flex-direction: column; gap: 10px"><div style="display: flex; justify-content: space-between; align-items: center"><span style="font-weight: 600">Traded to Phoenix</span>{status("In progress")}</div>'
         f'{kv("Leaving", B.home)}{kv("Heading to", "Phoenix, AZ")}{kv("Report by", "Mar 6, 2027")}</div>', pad="16px"),
    timeline([("Request sent", "Mar 3 · 9:14 AM", "done"), ("Team approved", "Jordan Lee · Mar 3", "done"), ("Pick a Phoenix home", "2 recommended", "now"),
              ("Move out of Summerlin", "Walkthrough Mar 5", "todo"), ("Move in", "Mar 6", "todo")]),
    items([{"title": "Recommended homes", "sub": "2 near the Firebirds facility", "href": "RelocRecommended", "lead": iconbox("home", "accent")},
           {"title": "Move-out plan", "sub": "Summerlin 3BR · Mar 5", "href": "RelocMoveOut", "lead": iconbox("truck")},
           {"title": "Move-in plan", "sub": "Phoenix · Mar 6", "href": "RelocMoveIn", "lead": iconbox("key")},
           {"title": "Moving and setup help", "sub": "Future services", "href": "RelocServices", "lead": iconbox("sparkle")}]),
], nav=NAV), "reloc", "Athlete", "One place to follow a trade or release move end to end.", "P0",
    data="Relocation case, both bookings", states="No active relocation, pending approval, completed", perm="Athlete; authorized team staff")

add("RelocUpcoming", "Upcoming relocation", screen("Upcoming move", [
    topbar("Upcoming move", back="MyTrips"),
    banner("Season ends May 31", "Your stay ends with the season. Plan your next home now.", "accent", "calendar"),
    rows([("Current home", B.home), ("Move-out", "May 31, 2027"), ("Next city", "Not set")]),
    footer(button("Plan my next home", "RelocCity"), button("Extend instead", "ExtendStay", "secondary")),
]), "reloc", "Athlete", "Planned end-of-season move with a head start on the next home.", "P2",
    data="Booking end date", states="", perm="Athlete")

add("RelocEmergency", "Emergency relocation request", screen("Emergency move", [
    topbar(close="Trip"), hero("plane", "warning"), h1("Traded or released?"),
    p("We'll help you leave your current home and find one in your new city. Start now, add details later."),
    bullets(["Tell us why and where you're going", "We pause anything that's due soon while we review", "Your team housing contact is notified if you're on a team plan"]),
    rows([("Remaining rent and fees", pending())]),
    footer(button("Start relocation", "RelocReason"), button("Talk to support first", "SupportNew", "secondary")),
]), "reloc", "Athlete", "Entry for an urgent trade or release move.", "P0",
    data="", states="", perm="Athlete with active booking")

add("RelocReason", "Relocation reason", screen("Why are you moving?", [
    topbar("Relocation", back="RelocEmergency"), step(0),
    choices([("Traded", "Moving to a new team"), ("Released", "No longer with the team"), ("Assigned to affiliate", "Minor league or G League move"), ("Injury or rehab", "Moving for treatment"), ("Other", "")], 0),
    field("New team (if any)", "Phoenix Firebirds"),
    footer(button("Continue", "RelocCity")),
]), "reloc", "Athlete", "Capture why the athlete is moving.", "P0",
    data="Reason, new team", states="", perm="Athlete")

add("RelocCity", "Destination city", screen("Where to?", [
    topbar("Relocation", back="RelocReason"), step(1),
    searchbar("City or facility", "q"),
    items([{"title": "Phoenix, AZ", "sub": "Firebirds practice facility · 14 homes", "lead": iconbox("pin", "accent"), "href": "RelocDate"},
           {"title": "Scottsdale, AZ", "sub": "22 min to facility · 9 homes", "lead": iconbox("pin"), "href": "RelocDate"},
           {"title": "Tempe, AZ", "sub": "18 min to facility · 6 homes", "lead": iconbox("pin"), "href": "RelocDate"}]),
]), "reloc", "Athlete", "Pick the new city or facility.", "P0",
    data="Cities with inventory", states="No homes in city", perm="Athlete")

cal, calc = calendar("March 2027", 1, 31, "mv", sel=6, default=6)
add("RelocDate", "Move date", screen("Move date", [
    topbar("Relocation", back="RelocCity"), step(2), p("When do you need to be in Phoenix?"),
    cal, rows([("Move out of Summerlin", "Mar 5"), ("Move in to Phoenix", "Mar 6")]),
    footer(button("Continue", "RelocRecommended")),
], controls=[calc]), "reloc", "Athlete", "Choose move-out and move-in dates.", "P0",
    data="Dates", states="", perm="Athlete")

add("RelocRecommended", "Recommended housing", screen("Recommended", [
    topbar("Relocation", back="RelocDate"), step(3), p("Available Mar 6 for at least 31 nights, near the Firebirds facility."),
    items([{"title": "Arcadia 2BR · $5,200/mo", "sub": "11 min to facility · gated · verified host", "href": "Listing", "lead": thumb("living")},
           {"title": "Biltmore townhome · $6,100/mo", "sub": "15 min · garage · pets ok", "href": "Listing", "lead": thumb("townhome")}]),
    footer(button("Choose Arcadia 2BR", "RelocLeaseReview"), button("Compare", "CompareListings", "secondary")),
]), "reloc", "Athlete", "Homes ready for the move date, nearest first.", "P0",
    data="Matching listings", states="None available", perm="Athlete")

add("RelocLeaseReview", "Current lease review", screen("Your current home", [
    topbar("Relocation", back="RelocRecommended"), step(4),
    rows([("Agreement", "LA-1042"), ("Ends", "May 31, 2027"), ("Paid through", "Mar 31, 2027"), ("Deposit", money(DEPOSIT) + " held")]),
    banner("Early exit terms", "What you owe after leaving early is a business decision still being made. Nothing is charged until it's set and you see it.", "warning", "alert"),
    rows([("Notice period", pending()), ("Remaining rent", pending())]),
    footer(button("Continue", "RelocationApproval")),
]), "reloc", "Athlete", "What happens to the current agreement, with unset terms marked.", "P0",
    data="Agreement, payments", states="", perm="Athlete")

add("RelocationApproval", "Relocation approval", screen("Review and submit", [
    topbar("Relocation", back="RelocLeaseReview"), step(5),
    rows([("Reason", "Traded · Phoenix Firebirds"), ("Leave Summerlin", "Mar 5"), ("New home", "Arcadia 2BR"), ("Move in", "Mar 6"), ("Approval", "Jordan Lee (team housing)")]),
    p("Your team approves the new home before it's booked. The host of Arcadia 2BR also has to accept.", 13),
    footer(button("Send for approval", "RelocationStatus")),
]), "reloc", "Athlete", "Final review before the team and hosts are asked.", "P0",
    data="Relocation request", states="Sending, failed", perm="Athlete")

add("RelocationStatus", "Relocation status", screen("Relocation status", [
    topbar("Relocation status", back="RelocationDashboard"), status("Pending"),
    timeline([("Request sent", "Mar 3 · 9:14 AM", "done"), ("Team approval", "Jordan Lee · approved", "done"), ("Host acceptance", "Arcadia 2BR · waiting", "now"), ("Payment", "First period of new home", "todo")]),
    banner("Response time", "Hosts have 24 hours to respond in the prototype. The real window is a pending decision.", "accent", "clock"),
    footer(button("Message support", "SupportNew", "secondary")),
]), "reloc", "Athlete", "Where the relocation request stands.", "P0",
    data="Case status", states="Pending, approved, declined", perm="Athlete; team staff")

add("RelocMoveOut", "Move-out coordination", screen("Move-out", [
    topbar("Move out of Summerlin", back="RelocationDashboard"),
    rows([("Walkthrough", "Mar 5 · 10:00 AM"), ("Host", "Dana R."), ("Keys", "Leave in lockbox"), ("Photos", "Take before you leave")]),
    timeline([("Pack and clean", "Mar 4", "now"), ("Move-out photos", "Room by room", "todo"), ("Walkthrough", "Mar 5", "todo"), ("Deposit review", "After walkthrough", "todo")]),
    footer(button("Start move-out photos", "MoveOut")),
]), "reloc", "Athlete", "Steps to leave the current home cleanly.", "P1",
    data="Move-out plan", states="", perm="Athlete; host")

add("RelocMoveIn", "New move-in coordination", screen("Move-in", [
    topbar("Move in to Arcadia 2BR", back="RelocationDashboard"),
    art("living", 140, 16, "Arcadia 2BR"),
    rows([("Arrive", "Mar 6 after 3 PM"), ("Door code", "Unlocks 24 h before"), ("Parking", "Space 14")]),
    footer(button("Move-in details", "CheckInDetails")),
]), "reloc", "Athlete", "Arrival plan for the new home.", "P1",
    data="Check-in details", states="Locked until confirmed", perm="Athlete")

add("RelocCompleted", "Relocation completed", screen("Relocation done", [
    state_screen("check", "success", "You're settled in Phoenix", "Your Summerlin stay is closed and Arcadia 2BR is active.",
                 rows([("Summerlin deposit", "Under review"), ("New stay", "PK-1088 · active")])),
    footer(button("Go to my trip", "ActiveStay"), button("Rate the move", "Review", "secondary")),
]), "reloc", "Athlete", "Wrap-up after both moves finish.", "P1",
    data="Case summary", states="", perm="Athlete")

SERV = [("RelocFurnishing", "Furnishing", "sofa", "Rent furniture for unfurnished homes"), ("RelocMoving", "Moving help", "truck", "Packers and movers between cities"),
        ("RelocUtilities", "Utilities setup", "plug", "Power, water and trash in your name"), ("RelocInternet", "Internet setup", "wifi", "Fast internet before you arrive"),
        ("RelocLocal", "Local services", "map", "Cleaners, trainers, chefs nearby"), ("RelocConcierge", "Relocation concierge", "sparkle", "One person who handles the whole move")]
add("RelocServices", "Relocation services", screen("Moving help", [
    topbar("Moving and setup", back="RelocationDashboard"), future_ribbon(),
    p("Ideas for services that could make moves easier. None are available yet and no partners are chosen."),
    items([{"title": t, "sub": s, "href": n, "lead": iconbox(ic)} for n, t, ic, s in SERV]),
]), "reloc", "Athlete", "Hub for possible future move services.", "P3", scope="Future",
    data="", states="", perm="Athlete")

for n, t, ic, s in SERV:
    add(n, t, screen(t, [
        topbar(t, back="RelocServices"), future_ribbon(), hero(ic, "accent"), h1(t), p(s + "."),
        rows([("Partner", pending("Not chosen")), ("Pricing", pending()), ("Available in", pending())]),
        footer(button("Tell me when it's ready", "RelocServices", "secondary", "bell")),
    ]), "reloc", "Athlete", f"Future service concept: {s.lower()}.", "P3", scope="Future", data="", states="", perm="Athlete")
