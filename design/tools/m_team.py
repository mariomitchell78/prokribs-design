from kit2 import *
from reg import add

B, B2, B3 = BOOKINGS["PK-1042"], BOOKINGS["PK-1057"], BOOKINGS["PK-1063"]
TEAM = "Las Vegas Sentinels"
NAVD, NAVR, NAVH, NAVB, NAVM = (("team", x) for x in ("Dashboard", "Roster", "Housing", "Budget", "More"))
MAR = B2.first.charge + B3.periods[1].charge   # team-paid March charges
BUDGET = 12000000
COMMITTED = B2.total_stay - DEPOSIT + B3.total_stay - DEPOSIT
SCOPE = banner("Your access", "You manage 18 athletes on the Sentinels roster. You only see housing records for them.", "accent", "lock")


def ath(i, n, st, sub, href="TeamAthlete"):
    return {"title": n, "sub": sub, "right": status(st), "href": href, "lead": avatar(i)}


add("TeamDashboard", "Team dashboard", screen("Team dashboard", [
    hstack(['<img src="{{logo}}" alt="ProKribs" style="height: 24px; width: 96px">', '<div style="flex: 1"></div>', pill("Coordinator", "accent")]),
    h1(TEAM, 26), p("2027 season · Jordan Lee, Housing Coordinator", 13),
    grid([stat("11", "Housed", "success", "TeamAssignments"), stat("4", "Searching", "warning", "TeamHousing"), stat("3", "Not started", None, "TeamHousing"),
          stat("2", "Pending approvals", "accent", "TeamPending"), stat("3", "Arrivals in 14 days", None, "TeamArrivals"), stat("1", "Relocation alert", "danger", "TeamRelocAlerts")], 3, 8),
    card(f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="display: flex; justify-content: space-between"><span style="font-weight: 600">Housing budget</span><a href="TeamBudget.dc.html" style="font-size: 13px; font-weight: 600">Details</a></div>'
         f'{progress(int(COMMITTED * 100 / BUDGET))}<div style="display: flex; justify-content: space-between; font-size: 12px; color: var(--pk-muted)"><span>{money(COMMITTED, True)} committed</span><span>{money(BUDGET)} season</span></div></div>', pad="14px"),
    section("Recent activity", "All", "TeamActivity"),
    items([ath("TW", "Tyler W. signed his lease", "Signed", "Henderson 2BR · 1 h ago", "TeamAssignmentDetail"), ath("KR", "Kai R. needs your approval", "Pending", "Desert modern 2BR · 3 h ago", "TeamApproval")]),
], nav=NAVD), "team", "Team housing coordinator", "Season snapshot: who is housed, what needs approval, budget and alerts.", "P0",
    data="Roster housing counts, approvals, budget, alerts", states="Loading, empty roster", perm="Team coordinator; own team only")

add("TeamActivity", "Housing activity overview", screen("Activity", [
    topbar("Housing activity", back="TeamDashboard"),
    bars([2, 5, 4, 3, 1, 0, 2], ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"], 100, 2, lambda v: str(v)),
    p("Move-ins per month this season", 12),
    items([ath("TW", "Tyler W. · lease signed", "Signed", "Mar 2"), ath("DA", "Devin A. · moved in", "Active", "Feb 1"),
           ath("MJ", "Marcus J. · extension requested", "Requested", "Feb 27"), ath("KR", "Kai R. · team approval needed", "Pending", "Today", "TeamApproval")]),
], nav=NAVD), "team", "Team housing coordinator", "Timeline of housing events across the roster.", "P1",
    data="Housing events", states="Empty", perm="Own team")

add("TeamArrivals", "Upcoming arrivals", screen("Arrivals", [
    topbar("Upcoming arrivals", back="TeamDashboard"),
    items([ath("TW", "Tyler W.", "Confirmed", "Mar 10 · Henderson 2BR · lease signed", "TeamMoveIn"), ath("SM", "Sam M.", "Pending signature", "Mar 12 · Downtown 1BR", "TeamAssignmentDetail"),
           ath("KR", "Kai R.", "Pending", "Mar 15 · waiting on team approval", "TeamApproval")]),
    p("Arrivals in the next 14 days.", 13),
], nav=NAVD), "team", "Team housing coordinator", "Athletes moving in soon and anything blocking them.", "P1",
    data="Upcoming move-ins", states="Empty", perm="Own team")

add("TeamDepartures", "Upcoming departures", screen("Departures", [
    topbar("Upcoming departures", back="TeamDashboard"),
    items([ath("DA", "Devin A.", "Upcoming", "Apr 30 · Lake view 4BR"), ath("MJ", "Marcus J.", "Requested", "May 31 · extension to Jun 14 requested")]),
    banner("Playoffs", "If the team advances, extend stays before departure dates.", "accent", "trophy"),
], nav=NAVD), "team", "Team housing coordinator", "Athletes leaving soon and possible extensions.", "P1",
    data="Upcoming move-outs", states="Empty", perm="Own team")

add("TeamAssignments", "Active housing assignments", screen("Assignments", [
    topbar("Housing"), searchbar("Search athletes or homes"),
    items([ath("MJ", "Marcus J.", "Active", f"{B.home} · {B.dates}", "TeamAssignmentDetail"), ath("DA", "Devin A.", "Active", f"{B3.home} · {B3.dates}", "TeamAssignmentDetail"),
           ath("TW", "Tyler W.", "Confirmed", f"{B2.home} · {B2.dates}", "TeamAssignmentDetail")]),
    hstack([button("Find homes", "TeamSearch", "secondary", "search"), button("Assign", "TeamAssign", "secondary", "plus")]),
], nav=NAVH), "team", "Team housing coordinator", "Every athlete with a home and their dates.", "P0",
    data="Assignments", states="Empty", perm="Own team")

add("TeamPending", "Pending approvals", screen("Approvals", [
    topbar("Pending approvals", back="TeamDashboard"),
    items([ath("KR", "Kai R. · Desert modern 2BR", "Pending", "Team approval · $5,200 a month", "TeamApproval"),
           ath("SM", "Sam M. · Mar invoice share", "Pending", "Payment approval · " + money(B2.first.charge), "TeamPaymentApproval")]),
], nav=NAVD), "team", "Team housing coordinator", "Everything waiting on the team.", "P0",
    data="Approval requests", states="Empty (all clear)", perm="Coordinator with approve permission")

add("TeamRelocAlerts", "Relocation alerts", screen("Relocation alerts", [
    topbar("Relocation alerts", back="TeamDashboard"),
    items([ath("JO", "Jordan O. traded to Phoenix", "Urgent", "Must leave Downtown 1BR by Mar 22", "TeamTradeReloc")]),
    banner("How alerts work", "Alerts appear when the team records a trade, release or emergency for an athlete you manage.", "accent", "bell"),
], nav=NAVD), "team", "Team housing coordinator", "Trades, releases and emergencies that need housing action.", "P0",
    data="Relocation events", states="Empty", perm="Own team")

add("TeamAthlete", "Athlete profile and housing status", screen("Athlete", [
    topbar("Marcus Johnson", back="TeamHousing"),
    hstack([avatar("MJ", 56), f'<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-weight: 600; font-size: 16px">Marcus Johnson</span>{verified_badge(True)}<span style="font-size: 12px; color: var(--pk-muted)">Active roster · #23</span></div>']),
    card(f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="display: flex; justify-content: space-between"><span style="font-weight: 600">Housing status</span>{status("Housed")}</div>'
         f'{kv("Home", B.home)}{kv("Dates", B.dates)}{kv("Paid by", "Athlete")}</div>', pad="14px"),
    items([{"title": "Housing history", "sub": "2 stays", "href": "TeamAthleteHistory", "lead": iconbox("history")},
           {"title": "Assignment details", "sub": B.id, "href": "TeamAssignmentDetail", "lead": iconbox("home")}]),
    button("Remove from roster", "TeamRemoveAthlete", "ghost"),
], nav=NAVR), "team", "Team housing coordinator", "One athlete's profile, verification and current housing.", "P0",
    data="Athlete (limited fields), assignment", states="", perm="Own team; no payments or messages")

add("TeamInviteAthlete", "Add or invite athlete", screen("Invite athlete", [
    topbar("Invite athlete", back="TeamHousing"),
    field("Athlete name", "Luis Barrera"), field("Email or mobile", "(702) 555-0199"), select("Roster status", ["Active roster", "Practice squad", "Two-way contract"]),
    rows([("Team pays housing", toggle(False)), ("Budget", "$6,000 a month", {"href": "TeamAllocation"})]),
    p("They get a text with a link to join ProKribs and verify their identity.", 13),
    footer(button("Send invite", "TeamPendingInvite")),
]), "team", "Team housing coordinator", "Add an athlete to the team's managed roster.", "P0",
    data="Invite fields", states="Validation, duplicate", perm="Coordinator with invite permission")

add("TeamPendingInvite", "Pending athlete invitation", screen("Invite sent", [
    topbar("Luis Barrera", back="TeamHousing"), status("Invited"),
    timeline([("Invite sent", "Today, 10:12 AM", "done"), ("Account created", "Waiting", "now"), ("Verified", "ID, selfie and status", "todo"), ("Ready to house", "", "todo")]),
    footer(button("Resend invite", None, "secondary"), button("Cancel invite", "TeamHousing", "ghost"), note="Invites expire in 7 days"),
]), "team", "Team housing coordinator", "Track an invite until the athlete is verified.", "P1",
    data="Invite status", states="Expired", perm="Own team")

rm, rmc = sheet("rma", "Remove Marcus from the roster?", p("You'll lose access to his housing records. His booking and lease stay in place and are his.", 14), "Remove", "TeamHousing", True)
add("TeamRemoveAthlete", "Remove athlete from roster", screen("Remove athlete", [
    topbar("Remove athlete", back="TeamAthlete"),
    p("Removing an athlete ends the team's access. It doesn't cancel any booking."),
    select("Reason", ["Traded", "Released", "Retired", "Added by mistake"]),
    rows([("Active booking", B.id), ("Team-paid", "No")]),
    footer(open_btn("rma", "Remove from roster", "danger")),
], overlay=rm, controls=[rmc]), "team", "Team housing coordinator", "Remove an athlete with a confirmation; bookings stay with the athlete.", "P1",
    data="Roster membership", states="Confirmation required", perm="Coordinator with roster permission")

add("TeamAthleteHistory", "Athlete housing history", screen("Housing history", [
    topbar("Marcus J. · history", back="TeamAthlete"),
    items([{"title": B.home, "sub": B.dates, "right": status("Active"), "lead": thumb("living")},
           {"title": "Downtown loft", "sub": "Sep 1 to Nov 30, 2026", "right": status("Completed"), "lead": thumb("bedroom")}]),
], nav=NAVR), "team", "Team housing coordinator", "Past and current stays for one athlete.", "P2",
    data="Past assignments", states="Empty", perm="Own team")

add("TeamSearch", "Search properties for athletes", screen("Find homes", [
    topbar("Find homes for athletes", back="TeamAssignments"),
    select("For", ["Kai R. · arrives Mar 15", "Luis B. · invited", "Any athlete"]), searchbar("Area, home or feature"),
    (lambda c: c[0])(chips("tf", ["Under 20 min", "Pets OK", "3+ bd", "Team budget"])),
    items([{"title": "Desert modern 2BR", "sub": "Henderson · 17 min · $5,200 a month", "right": status("Live"), "href": "TeamRecommend", "lead": thumb("exterior")},
           {"title": "Lake view 4BR", "sub": "Summerlin · 16 min · free Jun 1", "right": status("Live"), "href": "TeamRecommend", "lead": thumb("pool")}]),
], nav=NAVH, controls=[chips("tf", ["Under 20 min", "Pets OK", "3+ bd", "Team budget"])[1]]), "team", "Team housing coordinator", "Search homes with an athlete's needs in mind.", "P0",
    data="Listings, athlete needs", states="No results", perm="Coordinator")

RA, RAC = segtabs("ra", ["Recommend", "Assign", "Book for them"])
add("TeamRecommend", "Recommend property to athlete", screen("Recommend", [
    topbar("Desert modern 2BR", back="TeamSearch"), art("exterior", 130, 16),
    p("Choose what to do for Kai R."), RA,
    panel("ra", 0, banner("Recommend", "Kai gets the listing with your note and decides himself.", "accent", "share")),
    panel("ra", 1, banner("Assign", "The team picks this home. Kai approves before anything is booked.", "accent", "home")),
    panel("ra", 2, banner("Book on his behalf", "The team sends the request. Kai and a team approver must both approve.", "warning", "users")),
    textarea("Note to Kai", "Close to the facility and allows dogs.", h=70),
    footer(button("Continue", "TeamAssign")),
], controls=[RAC]), "team", "Team housing coordinator", "Recommend, assign or book a home for an athlete.", "P0",
    data="Listing, athlete", states="", perm="Coordinator with housing permission")

add("TeamAssign", "Assign property to athlete", screen("Assign home", [
    topbar("Assign home", back="TeamRecommend"),
    rows([("Athlete", "Kai R."), ("Home", "Desert modern 2BR"), ("Dates", "Mar 15 to Jul 31, 2027"), ("Price", "$5,200 a month"), ("Paid by", "Team", {"sub": "Per player contract · decision pending"})]),
    timeline([("Kai approves", "He reviews the home", "now"), ("Team approver approves", "Budget check", "todo"), ("Request sent to host", "", "todo")]),
    footer(button("Send to Kai for approval", "TeamBookOnBehalf")),
]), "team", "Team housing coordinator", "Propose an assignment that needs athlete and team approval.", "P0",
    data="Assignment draft", states="", perm="Coordinator")

add("TeamBookOnBehalf", "Request booking on behalf of athlete", screen("Book for athlete", [
    topbar("Request for Kai R.", back="TeamAssign"),
    banner("Both must approve", "This request only goes to the host after Kai and a team approver say yes.", "warning", "users"),
    rows([("Home", "Desert modern 2BR"), ("Dates", "Mar 15 to Jul 31"), ("Monthly rent", "$5,200"), ("Billed to", "Team consolidated bill")]),
    p("Final amounts are calculated by ProKribs when the host accepts.", 12),
    footer(button("Send request", "TeamApproval")),
]), "team", "Team housing coordinator", "Send a booking request for an athlete with dual approval.", "P1",
    data="Booking request", states="Pending approvals", perm="Coordinator with booking permission")

add("TeamAthleteApproval", "Athlete approval (athlete view)", screen("Approve home", [
    topbar(close="Home"), pill("From your team", "accent"),
    h1("The Sentinels picked a home for you", 24), art("exterior", 130, 16),
    rows([("Home", "Desert modern 2BR · Henderson"), ("Dates", "Mar 15 to Jul 31"), ("Commute", "17 min to facility"), ("Paid by", "Team")]),
    footer(button("Approve this home", "BookingConfirmed"), button("I'd rather choose", "Search", "secondary")),
]), "team", "Athlete", "The athlete approves a home the team picked.", "P0",
    data="Assignment", states="Approved, declined", perm="The assigned athlete")

ap, apc = sheet("tap", "Approve $5,200 a month for Kai?", p("This uses team budget. The host still has to accept.", 14), "Approve", "TeamDashboard")
add("TeamApproval", "Team approval", screen("Team approval", [
    topbar("Approval needed", back="TeamPending"),
    rows([("Athlete", "Kai R. · approved by athlete", {"tone": "success"}), ("Home", "Desert modern 2BR"), ("Dates", "Mar 15 to Jul 31"), ("Monthly rent", "$5,200"),
          ("Budget left after", money(BUDGET - COMMITTED - 2600000, True))]),
    footer(open_btn("tap", "Approve"), button("Decline", "TeamPending", "secondary")),
], overlay=ap, controls=[apc]), "team", "Team housing coordinator", "Team approver signs off on budget before the host gets the request.", "P0",
    data="Assignment, budget", states="Confirmation required", perm="Team approver role")

add("TeamAssignmentDetail", "Housing assignment details", screen("Assignment", [
    topbar(f"{B2.id} · Tyler W.", back="TeamAssignments"), status("Confirmed"),
    finsummary("PK-1057", "team", "Booking cost"),
    rows([("Paid by", "Team consolidated bill"), ("Lease", "Signed by both", {"tone": "success"})]),
], nav=NAVH), "team", "Team housing coordinator", "One assignment with the same numbers the athlete and host see.", "P0",
    data="Booking finance (central model)", states="", perm="Own team; team-paid bookings show amounts")

add("TeamMoveIn", "Upcoming move-in", screen("Move-in", [
    topbar("Tyler W. moves in Mar 10", back="TeamArrivals"),
    timeline([("Lease signed", "Mar 2", "done"), ("First payment", money(B2.due_today) + " · team bill", "done"), ("Check-in details unlock", "Mar 8, 3 PM", "now"), ("Move-in checklist", "Tyler, by Mar 11", "todo")]),
    banner("You don't see the door code", "Check-in details go only to the athlete.", "accent", "lock"),
], nav=NAVH), "team", "Team housing coordinator", "What's left before an athlete moves in.", "P1",
    data="Move-in readiness", states="", perm="Own team")

add("TeamReassign", "Housing reassignment", screen("Reassign", [
    topbar("Move Sam M.", back="TeamAssignments"),
    p("Choose a new home. The current booking follows the cancellation or relocation policy."),
    rows([("Current", "Downtown 1BR · Mar 12 to Jun 30"), ("Reason", "Roommate request")]),
    items([{"title": "Lake view 4BR", "sub": "Share with Devin A. · free Mar 12", "href": "TeamAssign", "lead": thumb("pool")}]),
    rows([("Policy for current booking", pending())]),
]), "team", "Team housing coordinator", "Move an athlete to a different home.", "P2",
    data="Current and candidate homes", states="", perm="Coordinator")

add("TeamEmergencyReloc", "Emergency relocation (team)", screen("Emergency relocation", [
    topbar("Emergency relocation", back="TeamRelocAlerts"),
    banner("Safety first", "If anyone is in danger, call 911. Then start a move here.", "danger", "alert"),
    select("Athlete", ["Devin A. · Lake view 4BR"]), select("Reason", ["Home unsafe", "Flood or fire", "Security concern", "Other"]),
    field("Needs a new home by", "Tonight"),
    footer(button("Start emergency move", "RelocationStatus", "danger")),
]), "team", "Team housing coordinator", "Start an urgent move for an athlete.", "P1",
    data="Athlete, reason, deadline", states="", perm="Coordinator")

add("TeamTradeReloc", "Trade or release relocation (team)", screen("Trade relocation", [
    topbar("Jordan O. · traded", back="TeamRelocAlerts"),
    rows([("From", "Downtown 1BR, Las Vegas"), ("Last night", "Mar 22"), ("New team", "Phoenix Firebirds (fictional)")]),
    timeline([("Trade recorded", "Today", "done"), ("Early move-out", "Requested for Jordan", "now"), ("Hand off to new team", "Phoenix coordinator invited", "todo")]),
    footer(button("Request early move-out", "EarlyExit"), button("Invite Phoenix coordinator", None, "secondary")),
]), "team", "Team housing coordinator", "Close out housing for a traded or released athlete.", "P1",
    data="Relocation, booking", states="", perm="Coordinator")

add("TeamBudget", "Team housing budget", screen("Budget", [
    topbar("Housing budget"),
    card(f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 13px; color: var(--pk-muted)">2027 season budget</span><span style="font: 800 30px Outfit, Inter, sans-serif">{money(BUDGET)}</span>'
         f'{progress(int(COMMITTED * 100 / BUDGET))}{kv("Committed", money(COMMITTED, True))}{kv("Remaining", money(BUDGET - COMMITTED, True))}</div>', pad="16px"),
    items([{"title": "Per-athlete allocation", "sub": "18 athletes", "href": "TeamAllocation", "lead": iconbox("users")},
           {"title": "Monthly expenses", "sub": "Mar: " + money(MAR), "href": "TeamExpenses", "lead": iconbox("chart")},
           {"title": "Consolidated bill", "sub": "Due Mar 15", "href": "TeamBilling", "lead": iconbox("receipt")},
           {"title": "Reports", "sub": "Export for finance", "href": "TeamReports", "lead": iconbox("download")}]),
], nav=NAVB), "team", "Team housing coordinator", "Season budget, committed spend and where to drill in.", "P0",
    data="Budget, commitments", states="", perm="Coordinator with finance permission")

add("TeamAllocation", "Budget allocation per athlete", screen("Allocation", [
    topbar("Per athlete", back="TeamBudget"),
    items([{"title": "Tyler W.", "sub": f"Allocated $6,000/mo · using {money(B2.monthly)}", "right": status("Paid"), "lead": avatar("TW")},
           {"title": "Devin A.", "sub": f"Allocated $7,500/mo · using {money(B3.monthly)}", "right": status("Paid"), "lead": avatar("DA")},
           {"title": "Marcus J.", "sub": "Pays his own housing", "right": status("Not started"), "lead": avatar("MJ")},
           {"title": "Kai R.", "sub": "Allocated $6,000/mo · pending $5,200", "right": status("Pending"), "lead": avatar("KR")}]),
    p("Team-paid amounts include the 10% guest service fee.", 12),
], nav=NAVB), "team", "Team housing coordinator", "How much each athlete may spend and is spending.", "P1",
    data="Allocations", states="", perm="Finance permission")

add("TeamExpenses", "Monthly housing expenses", screen("Expenses", [
    topbar("Monthly expenses", back="TeamBudget"),
    bars([B3.first.charge, B3.periods[1].charge + B2.first.charge, B3.periods[2].charge + B2.periods[1].charge, B2.periods[2].charge, B2.periods[3].charge, B2.final_partial.charge],
         ["Feb", "Mar", "Apr", "May", "Jun", "Jul"], 120, 1, lambda v: "${:,.0f}".format(v / 100)),
    items([{"title": "Mar 2027", "sub": "Devin A. + Tyler W.", "right": f'<b>{money(MAR)}</b>', "href": "TeamExpenseDetail"},
           {"title": "Jul 2027", "sub": "Tyler W. final partial", "right": f'<b>{money(B2.final_partial.charge, True)}</b>', "href": "TeamExpenseDetail"}]),
], nav=NAVB), "team", "Team housing coordinator", "Team-paid housing cost by month.", "P1",
    data="Team charges by month", states="", perm="Finance permission")

add("TeamBilling", "Consolidated billing", screen("Consolidated bill", [
    topbar("March bill", back="TeamBudget"), status("Due"),
    rows([("Devin A. · Mar 1 period", money(B3.periods[1].charge)), ("Tyler W. · first period", money(B2.first.charge)), ("Tyler W. · deposit", money(DEPOSIT)),
          ("Total due Mar 15", f'<b style="color: var(--pk-text)">{money(MAR + DEPOSIT)}</b>')]),
    rows([("Billing method", "ACH from team account"), ("Billing terms", pending())]),
    footer(button("Send for payment approval", "TeamPaymentApproval"), button("Invoice history", "TeamInvoices", "secondary")),
]), "team", "Team housing coordinator", "One bill for all team-paid housing in a month.", "P1",
    data="Team charges", states="Paid, overdue", perm="Finance permission")

add("TeamInvoices", "Team invoice history", screen("Team invoices", [
    topbar("Invoices", back="TeamBilling"),
    items([{"title": "TB-2027-03", "sub": "March · 2 athletes", "right": f'<b>{money(MAR + DEPOSIT)}</b>{status("Due")}', "href": "TeamBilling"},
           {"title": "TB-2027-02", "sub": "February · 1 athlete", "right": f'<b>{money(B3.due_today)}</b>{status("Paid")}', "href": "TeamExpenseDetail"}]),
], nav=NAVB), "team", "Team housing coordinator", "Past consolidated bills.", "P2",
    data="Team invoices", states="Empty", perm="Finance permission")

add("TeamExpenseDetail", "Expense details", screen("Expense", [
    topbar("Feb · Devin A.", back="TeamExpenses"),
    finsummary("PK-1063", "team", "Booking cost"),
    rows([("Paid", "Feb 1 · team ACH"), ("Invoice", "TB-2027-02")]),
]), "team", "Team housing coordinator", "Breakdown of one team-paid booking.", "P2",
    data="Booking finance", states="", perm="Finance permission")

pa, pac = sheet("pay", f"Approve {money(MAR + DEPOSIT)}?", p("The team account is charged on Mar 15.", 14), "Approve payment", "TeamBudget")
add("TeamPaymentApproval", "Payment approval", screen("Approve payment", [
    topbar("Payment approval", back="TeamPending"),
    rows([("Bill", "TB-2027-03"), ("Amount", money(MAR + DEPOSIT)), ("Requested by", "Jordan Lee"), ("Approver", "You · Finance director")]),
    footer(open_btn("pay", "Approve"), button("Send back", "TeamPending", "secondary")),
], overlay=pa, controls=[pac]), "team", "Team housing coordinator", "Finance approves a consolidated bill.", "P1",
    data="Bill", states="Confirmation required", perm="Team approver with finance permission")

RP, RPC = segtabs("rp", ["Monthly", "By athlete", "Season"])
add("TeamReports", "Expense reports", screen("Reports", [
    topbar("Reports", back="TeamBudget"), RP,
    panel("rp", 0, rows([("Feb", money(B3.first.charge + DEPOSIT)), ("Mar", money(MAR + DEPOSIT)), ("Apr", money(B3.periods[2].charge + B2.periods[1].charge))])),
    panel("rp", 1, rows([("Devin A.", money(B3.total_stay)), ("Tyler W.", money(B2.total_stay, True))])),
    panel("rp", 2, rows([("Committed", money(COMMITTED, True)), ("Budget", money(BUDGET))])),
    footer(button("Export report", "TeamReportExport")),
], controls=[RPC]), "team", "Team housing coordinator", "Spending reports for team finance.", "P2",
    data="Aggregated charges", states="", perm="Finance permission")

FX, FXC = segtabs("fx", ["CSV", "PDF", "Excel"])
add("TeamReportExport", "Report export", screen("Export", [
    topbar("Export report", back="TeamReports"), FX,
    select("Range", ["2027 season", "March 2027", "Custom"]),
    rows([("Include athlete names", toggle(True)), ("Include deposits", toggle(True))]),
    footer(button("Export", None, "primary", "download"), note="Exports contain personal data. Share only inside the team."),
], controls=[FXC]), "team", "Team housing coordinator", "Download a report in a chosen format.", "P2",
    data="Report parameters", states="Generating, ready, failed", perm="Finance permission")

add("TeamStaff", "Team staff directory", screen("Staff", [
    topbar("Team staff", back="TeamSettings"),
    items([{"title": "Jordan Lee", "sub": "Housing Coordinator · you", "right": pill("Owner", "accent"), "lead": avatar("JL")},
           {"title": "Alex Rivera", "sub": "Finance Director", "right": pill("Approver", "success"), "href": "TeamPermissions", "lead": avatar("AR")},
           {"title": "Casey Ng", "sub": "Player Relations", "right": pill("Viewer", "muted"), "href": "TeamPermissions", "lead": avatar("CN")}]),
    button("Invite staff", "TeamInviteStaff", "secondary", "plus"),
], nav=NAVM), "team", "Team housing coordinator", "Who on the team can use the portal.", "P1",
    data="Staff members and roles", states="", perm="Team owner")

add("TeamInviteStaff", "Invite team staff", screen("Invite staff", [
    topbar("Invite staff", back="TeamStaff"),
    field("Name", "Morgan Price"), field("Work email", "mprice@sentinels.example"), select("Role", ["Viewer", "Coordinator", "Approver", "Owner"]),
    footer(button("Send invite", "TeamStaff"), note="Team staff join by invite only"),
]), "team", "Team housing coordinator", "Invite a staff member with a role.", "P1",
    data="Invite fields", states="Validation", perm="Team owner")

add("TeamRoles", "Staff roles", screen("Roles", [
    topbar("Roles", back="TeamSettings"),
    items([{"title": "Owner", "sub": "Everything, including staff and billing", "href": "TeamPermissions", "lead": iconbox("key")},
           {"title": "Approver", "sub": "Approves homes and payments", "href": "TeamPermissions", "lead": iconbox("check")},
           {"title": "Coordinator", "sub": "Searches, assigns and invites athletes", "href": "TeamPermissions", "lead": iconbox("home")},
           {"title": "Viewer", "sub": "Sees housing status only", "href": "TeamPermissions", "lead": iconbox("eye")}]),
]), "team", "Team housing coordinator", "What each team role can do.", "P1",
    data="Role definitions", states="", perm="Team owner")

add("TeamPermissions", "Staff permissions", screen("Permissions", [
    topbar("Alex Rivera · Approver", back="TeamStaff"),
    rows([("See housing status", toggle(True)), ("Assign homes", toggle(False)), ("Approve homes", toggle(True)), ("Approve payments", toggle(True)),
          ("Export reports", toggle(True)), ("Manage staff", toggle(False))]),
    p("No team role can see athletes' messages, ID documents or check-in details.", 12),
    footer(button("Save", "TeamStaff")),
]), "team", "Team housing coordinator", "Fine-tune what one staff member can do.", "P1",
    data="Permissions", states="Saved", perm="Team owner")

add("TeamSettings", "Team settings", screen("More", [
    topbar("Team settings"),
    items([{"title": "Staff", "sub": "3 people", "href": "TeamStaff", "lead": iconbox("users")}, {"title": "Roles", "href": "TeamRoles", "lead": iconbox("key")},
           {"title": "Activity history", "href": "TeamActivityLog", "lead": iconbox("history")}, {"title": "Billing", "sub": "ACH · Sentinels operating", "href": "TeamBilling", "lead": iconbox("receipt")}]),
    rows([("Team name", TEAM), ("Season", "Feb 1 to Jun 30, 2027"), ("Facility address", "Used for commute times")]),
    SCOPE,
], nav=NAVM), "team", "Team housing coordinator", "Team profile, season and portal settings.", "P1",
    data="Team settings", states="", perm="Team owner")

add("TeamActivityLog", "Team activity history", screen("Team log", [
    topbar("Activity history", back="TeamSettings"),
    items([{"title": "Alex R. approved March bill", "sub": "Mar 12, 4:10 PM", "lead": iconbox("check", "success")},
           {"title": "Jordan L. assigned Desert modern 2BR to Kai R.", "sub": "Mar 1, 11:02 AM", "lead": iconbox("home")},
           {"title": "Jordan L. invited Luis B.", "sub": "Feb 28", "lead": iconbox("plus")},
           {"title": "Casey N. exported season report", "sub": "Feb 20", "lead": iconbox("download")}]),
]), "team", "Team housing coordinator", "Who on staff did what, and when.", "P2",
    data="Team audit events", states="", perm="Team owner")
