from kit2 import *
from reg import add

B, B2, B3 = BOOKINGS["PK-1042"], BOOKINGS["PK-1057"], BOOKINGS["PK-1063"]
NAVO, NAVU, NAVQ, NAVM, NAVX = (("admin", x) for x in ("Overview", "Users", "Queues", "Money", "More"))
DESK = p("Mobile admin covers urgent work. A desktop admin portal is still planned.", 12)


def u(i, n, sub, st, href="AdminUserDetail", tone=None):
    return {"title": n, "sub": sub, "right": status(st), "href": href, "lead": avatar(i, 36, tone)}


add("AdminUsers", "User directory", screen("Users", [
    topbar("Users"), searchbar("Search name, email or ID", "q"),
    (lambda c: c[0])(chips("ut", ["All", "Athletes", "Hosts", "Teams", "Suspended"])),
    '<sc-for list="{{rows}}" as="r" hint-placeholder-count="5"><a href="{{r.href}}" style="display: flex; align-items: center; gap: 12px; padding: 10px 14px; border-radius: 14px; background: var(--pk-card); border: 1px solid var(--pk-line); color: var(--pk-text)">'
    '<span style="width: 36px; height: 36px; border-radius: 50%; background: var(--pk-fill); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 12px">{{r.i}}</span>'
    '<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-weight: 600; font-size: 14px">{{r.n}}</span><span style="font-size: 12px; color: var(--pk-muted)">{{r.s}}</span></span>'
    '<span style="font-size: 11px; font-weight: 600; color: {{r.c}}">{{r.st}}</span></a></sc-for>',
    grid([button("Athletes", "AdminAthletes", "secondary"), button("Hosts", "AdminHosts", "secondary"), button("Teams", "AdminTeams", "secondary")], 3, 8),
], nav=NAVU, controls=[chips("ut", ["All", "Athletes", "Hosts", "Teams", "Suspended"])[1]], js_vals="""
    const all = [
      { i: 'MJ', n: 'Marcus Johnson', s: 'Athlete · Sentinels · PK-1042', st: 'Verified', t: 1, href: 'AdminUserDetail.dc.html' },
      { i: 'DR', n: 'Dana R.', s: 'Host · 2 properties', st: 'Verified', t: 2, href: 'AdminUserDetail.dc.html' },
      { i: 'LS', n: 'Las Vegas Sentinels', s: 'Team · 18 athletes', st: 'Active', t: 3, href: 'AdminTeams.dc.html' },
      { i: 'KR', n: 'Kai Robinson', s: 'Athlete · pending review', st: 'Under review', t: 1, href: 'AdminVerify.dc.html' },
      { i: 'BX', n: 'Blake X.', s: 'Athlete · 2 strikes', st: 'Suspended', t: 4, href: 'AdminReinstate.dc.html' } ];
    const q = (s.q || '').toLowerCase(); const f = s.ut ?? 0;
    const col = { Verified: 'var(--pk-success)', Active: 'var(--pk-success)', 'Under review': 'var(--pk-warning)', Suspended: 'var(--pk-danger)' };
    const rows = all.filter((r) => (f === 0 || r.t === f) && (!q || (r.n + r.s).toLowerCase().includes(q))).map((r) => Object.assign({}, r, { c: col[r.st] }));
    return { q: s.q || '', set_q: (e) => this.setState({ q: e.target.value }), rows };"""),
    "admin", "Administrator", "Find any user by name, email or ID and filter by type.", "P0",
    data="Users (paged, searchable)", states="Empty search, loading, error", perm="Admin; restricted admins see masked contact info")

add("AdminAthletes", "Athlete management", screen("Athletes", [
    topbar("Athletes", back="AdminUsers"),
    grid([stat("142", "Verified", "success"), stat("7", "In review", "warning", "AdminAthleteQueue"), stat("1", "Suspended", "danger")], 3),
    items([u("MJ", "Marcus Johnson", "Sentinels · active stay", "Verified"), u("KR", "Kai Robinson", "Submitted 2 h ago", "Under review", "AdminVerify"), u("BX", "Blake X.", "2 strikes", "Suspended", "AdminReinstate")]),
], nav=NAVU), "admin", "Administrator", "Athlete accounts with verification and standing.", "P1",
    data="Athletes", states="", perm="Admin")

add("AdminHosts", "Host management", screen("Hosts", [
    topbar("Hosts", back="AdminUsers"),
    grid([stat("38", "Verified hosts", "success"), stat("3", "In review", "warning", "AdminHostQueue"), stat("2", "Payout issues", "danger")], 3),
    items([u("DR", "Dana R.", "2 properties · 4.9 rating", "Verified"), u("CP", "Chris P.", "Co-host · 1 property", "Verified"), u("NH", "New host", "Ownership docs submitted", "Under review", "AdminHostQueue")]),
], nav=NAVU), "admin", "Administrator", "Host accounts, properties and payout health.", "P1",
    data="Hosts", states="", perm="Admin")

add("AdminTeams", "Team organization management", screen("Teams", [
    topbar("Teams", back="AdminUsers"),
    items([{"title": "Las Vegas Sentinels", "sub": "18 athletes · 3 staff · consolidated billing", "right": status("Active"), "lead": iconbox("trophy", "accent")},
           {"title": "Phoenix Firebirds", "sub": "Invited · pilot pending", "right": status("Invited"), "lead": iconbox("trophy")}]),
    rows([("Team staff are invited by", "Team owner or ProKribs admin"), ("Pilot terms", pending())]),
], nav=NAVU), "admin", "Administrator", "Team organizations, staff and pilot status.", "P1",
    data="Teams", states="", perm="Admin")

add("AdminUserDetail", "User details", screen("User", [
    topbar("Marcus Johnson", back="AdminUsers"),
    hstack([avatar("MJ", 56), f'<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-weight: 600">Athlete · ID U-2291</span>{verified_badge(True, "Verified Oct 23, 2026")}</div>']),
    rows([("Email", "m•••••@email.com"), ("Phone", "(702) •••-••41"), ("Team", "Las Vegas Sentinels"), ("Bookings", "PK-1042 active", {"href": "AdminBookingDetail"}), ("Strikes", "0 of 2"), ("Devices", "2")]),
    hstack([button("Suspend", "AdminSuspend", "secondary"), button("Request docs", "AdminRequestDocs", "secondary")]),
    p("Full contact details are revealed only after a logged reason.", 12),
]), "admin", "Administrator", "One user's account, standing and actions.", "P0",
    data="User record (masked by default)", states="", perm="Admin; reveal requires reason and is logged")

sp, spc = sheet("sus", "Suspend Marcus Johnson?", p("He can't book or message. His active stay continues unless you also end it.", 14), "Suspend account", "AdminUserDetail", True)
add("AdminSuspend", "Account suspension", screen("Suspend", [
    topbar("Suspend account", back="AdminUserDetail"),
    select("Reason", ["Second strike", "Payment fraud", "Identity mismatch", "Safety concern", "Other"]),
    textarea("Message to user", "Your account is suspended while we review a safety report.", h=80),
    rows([("Duration", "Until review ends"), ("Requires second admin", toggle(True))]),
    footer(open_btn("sus", "Suspend", "danger")),
], overlay=sp, controls=[spc]), "admin", "Administrator", "Suspend a user with reason, message and confirmation.", "P0",
    data="Suspension reason", states="Confirmation required", perm="Full admin only")

rp, rpc = sheet("rei", "Reinstate Blake X.?", p("They can book again. Strikes stay on record.", 14), "Reinstate", "AdminUsers")
add("AdminReinstate", "Account reinstatement", screen("Reinstate", [
    topbar("Blake X.", back="AdminUsers"), status("Suspended"),
    rows([("Suspended", "Jan 4 · second strike"), ("Appeal", "Submitted Jan 10", {"href": "AdminAppeal"})]),
    textarea("Note", "Appeal accepted. Host confirmed guest count was within limits.", h=80),
    footer(open_btn("rei", "Reinstate account")),
], overlay=rp, controls=[rpc]), "admin", "Administrator", "Lift a suspension with a note and confirmation.", "P1",
    data="Suspension, appeal", states="Confirmation required", perm="Full admin only")

add("AdminQueues", "Review queues", screen("Queues", [
    topbar("Queues"),
    items([{"title": "Athlete verification", "sub": "7 waiting · oldest 2 h", "right": status("Pending"), "href": "AdminAthleteQueue", "lead": iconbox("user", "warning")},
           {"title": "Host verification", "sub": "3 waiting", "right": status("Pending"), "href": "AdminHostQueue", "lead": iconbox("home", "warning")},
           {"title": "Property approval", "sub": "3 waiting", "right": status("Pending"), "href": "AdminPropertyQueue", "lead": iconbox("building", "warning")},
           {"title": "Appeals", "sub": "1 open", "right": status("Open"), "href": "AdminAppeal", "lead": iconbox("flag")},
           {"title": "Disputes", "sub": "1 open", "right": status("Open"), "href": "AdminDisputes", "lead": iconbox("ban", "danger")},
           {"title": "Damage claims", "sub": "2 open", "right": status("Open"), "href": "AdminClaims", "lead": iconbox("tool")},
           {"title": "Support tickets", "sub": "5 unassigned", "right": status("Open"), "href": "AdminTickets", "lead": iconbox("chat")}]),
], nav=NAVQ), "admin", "Administrator", "Every queue with counts, oldest first.", "P0",
    data="Queue counts", states="", perm="Admin; restricted admins see assigned queues")

add("AdminAthleteQueue", "Athlete verification queue", screen("Athlete queue", [
    topbar("Athlete verification", back="AdminQueues"),
    items([u("KR", "Kai Robinson", "ID matched · status proof uploaded · 2 h", "Under review", "AdminVerify"),
           u("LB", "Luis Barrera", "Team invite · ID pending", "Pending", "AdminVerify"),
           u("SM", "Sam M.", "Status proof cut off", "Needs changes", "AdminRequestDocs")]),
    DESK,
], nav=NAVQ), "admin", "Administrator", "Athletes waiting for verification, oldest first.", "P0",
    data="Verification requests", states="Empty", perm="Admin with verification permission")

add("AdminHostQueue", "Host verification queue", screen("Host queue", [
    topbar("Host verification", back="AdminQueues"),
    items([u("NH", "Nina H.", "ID matched · deed uploaded", "Under review", "AdminVerify"), u("RP", "Rob P.", "Lease + landlord letter", "Under review", "AdminVerify")]),
], nav=NAVQ), "admin", "Administrator", "Hosts waiting for identity and ownership checks.", "P0",
    data="Host verification requests", states="Empty", perm="Admin with verification permission")

add("AdminRequestDocs", "Request additional documentation", screen("Request documents", [
    topbar("Ask Sam M. for more", back="AdminAthleteQueue"),
    choices(["Clearer status proof", "Second ID", "Proof of address", "Other"], 0),
    textarea("Message", "Please upload a page that shows your name and the team name.", h=90),
    field("Due by", "Mar 8"),
    footer(button("Send request", "AdminAthleteQueue"), note="The member sees the More info needed screen"),
]), "admin", "Administrator", "Ask a member for a specific document with a deadline.", "P0",
    data="Request reason", states="", perm="Admin with verification permission")

ac, acc = segtabs("ap", ["Uphold", "Overturn"])
add("AdminAppeal", "Verification appeal (admin)", screen("Appeal", [
    topbar("Appeal AP-044", back="AdminQueues"),
    rows([("Member", "Blake X."), ("Appealing", "Second strike, Jan 4"), ("Submitted", "Jan 10")]),
    card('<div style="font-size: 14px; line-height: 1.5">"There were 4 overnight guests, which is the limit. The others left before 10 PM."</div>', pad="14px"),
    ac, textarea("Decision note", "", "Required", 70),
    footer(button("Send decision", "AdminQueues")),
], controls=[acc]), "admin", "Administrator", "Decide a member's appeal with a required note.", "P1",
    data="Appeal, original decision", states="", perm="Admin not involved in the original decision")

add("AdminPropertyQueue", "Property approval queue", screen("Property queue", [
    topbar("Property approval", back="AdminQueues"),
    items([{"title": "Desert modern 2BR", "sub": "Henderson · Dana R. · 3 of 5 photos", "right": status("Needs changes"), "href": "AdminListing", "lead": thumb("exterior")},
           {"title": "Canyon view 3BR", "sub": "Summerlin · Nina H.", "right": status("Under review"), "href": "AdminListing", "lead": thumb("living")}]),
], nav=NAVQ), "admin", "Administrator", "Listings waiting for approval.", "P0",
    data="Listing reviews", states="Empty", perm="Admin with listing permission")

pj, pjc = sheet("pr", "Reject Canyon view 3BR?", p("The host is told why and can't resubmit for 30 days.", 14), "Reject listing", "AdminPropertyQueue", True)
add("AdminPropertyReject", "Property rejection", screen("Reject listing", [
    topbar("Reject listing", back="AdminListing"),
    choices([("Can't verify ownership", "Documents don't match the address"), ("Photos misleading", ""), ("Unsafe or not as described", ""), ("Other", "")], 0),
    textarea("Message to host", "The deed address doesn't match the listing address.", h=80),
    banner("Request changes instead?", "Most listings can be fixed. Rejection is for listings that can't be.", "accent", "pen"),
    footer(open_btn("pr", "Reject listing", "danger")),
], overlay=pj, controls=[pjc]), "admin", "Administrator", "Reject a listing with reason and confirmation.", "P1",
    data="Rejection reason", states="Confirmation required", perm="Full admin")

add("AdminBookings", "Booking management", screen("Bookings", [
    topbar("Bookings"), searchbar("Search booking, athlete or home"),
    items([{"title": f"{B.id} · {B.athlete}", "sub": f"{B.home} · {B.dates}", "right": status("Active"), "href": "AdminBookingDetail"},
           {"title": f"{B2.id} · {B2.athlete}", "sub": f"{B2.home} · team-paid", "right": status("Confirmed"), "href": "AdminBookingDetail"},
           {"title": "PK-1071 · Kai R.", "sub": "Desert modern 2BR · awaiting team approval", "right": status("Pending"), "href": "AdminBookingDetail"}]),
], nav=NAVM), "admin", "Administrator", "All bookings, searchable.", "P1",
    data="Bookings", states="", perm="Admin")

add("AdminBookingDetail", "Booking details (admin)", screen("Booking", [
    topbar(B.id, back="AdminBookings"),
    finsummary("PK-1042", "admin", "Athlete side"),
    rows([("Host payout total", money(B.payout_total)), ("ProKribs fees", money(B.guest_fee_total + B.host_fee_total)), ("Deposit held", money(DEPOSIT))]),
]), "admin", "Administrator", "Admin view of a booking with the same numbers as athlete and host.", "P0",
    data="Booking finance (central model)", states="", perm="Admin")

TXS = [("TX-48213", f"{B.athlete} · first period + deposit", B.due_today, "Paid"), ("PO-5501", "Payout to Dana R.", B.first.payout, "Paid"),
       ("TX-48877", f"{B.athlete} · Mar period", B.recurring[0].charge, "Scheduled"), ("RF-1182", "Refund · duplicate fee", 60000, "In progress")]
add("AdminTransactions", "Transaction management", screen("Money", [
    topbar("Transactions"),
    grid([stat(money(B.guest_fee_total + B.host_fee_total + B2.guest_fee_total + B2.host_fee_total, True), "Fees booked 2027", "success"), stat("1", "Refund to approve", "warning", "AdminRefundApproval")]),
    items([{"title": n, "sub": s, "right": f'<b>{money(a)}</b>{status(st)}', "href": "AdminTransactionDetail"} for n, s, a, st in TXS]),
], nav=NAVM), "admin", "Administrator", "Charges, payouts and refunds across the platform.", "P0",
    data="Ledger", states="", perm="Admin with finance permission")

add("AdminTransactionDetail", "Transaction details (admin)", screen("Transaction", [
    topbar("TX-48213", back="AdminTransactions"), status("Paid"),
    rows([("First-period rent", money(B.first.rent)), ("Guest fee", money(B.first.guest_fee)), ("Deposit", money(DEPOSIT)), ("Charged", money(B.due_today)),
          ("Host payout from this", money(B.first.payout)), ("ProKribs fees", money(B.first.guest_fee + B.first.host_fee)), ("Stripe ID", "pi_demo_48213")]),
    p("Simulated data. Stripe is the system of record once connected.", 12),
]), "admin", "Administrator", "One charge split into rent, fees, deposit and payout.", "P1",
    data="Transaction", states="", perm="Finance permission")

rf, rfc = sheet("ra", "Approve $600 refund?", p("Sent to Visa 4242 for Marcus Johnson. This can't be reversed.", 14), "Approve refund", "AdminTransactions")
add("AdminRefundApproval", "Refund approval", screen("Refund approval", [
    topbar("RF-1182", back="AdminTransactions"),
    rows([("Member", "Marcus Johnson"), ("Charge", "TX-48213"), ("Requested", "$600 · duplicate fee"), ("System check", "Duplicate fee found", {"tone": "success"})]),
    footer(open_btn("ra", "Approve refund"), button("Decline", "AdminTransactions", "secondary")),
], overlay=rf, controls=[rfc]), "admin", "Administrator", "Approve or decline a refund with confirmation.", "P0",
    data="Refund request", states="Confirmation required", perm="Finance permission; above limit needs second approver")

add("AdminDisputes", "Dispute management", screen("Disputes", [
    topbar("Disputes", back="AdminQueues"),
    items([{"title": "DP-0217 · damage claim", "sub": "Dana R. vs Marcus J. · $350", "right": status("Open"), "href": "AdminDisputeDetail", "lead": iconbox("ban", "danger")}]),
], nav=NAVQ), "admin", "Administrator", "Open disputes between members.", "P1",
    data="Disputes", states="Empty", perm="Admin")

dd, ddc = segtabs("dv", ["Host", "Athlete", "Split"])
add("AdminDisputeDetail", "Dispute details", screen("Dispute", [
    topbar("DP-0217", back="AdminDisputes"),
    grid([art("living", 100, 12, "Move-in"), art("living", 100, 12, "Move-out")], 2, 8),
    rows([("Claim", "$350 · sofa arm"), ("Host evidence", "2 photos, repair quote"), ("Athlete evidence", "18 move-out photos")]),
    p("Decide for", 13), dd, textarea("Decision note", "", "Required, shared with both sides", 60),
    footer(button("Send decision", "AdminDisputes")),
], controls=[ddc]), "admin", "Administrator", "Compare evidence and decide a dispute.", "P1",
    data="Dispute evidence", states="", perm="Admin")

add("AdminClaims", "Damage claim management", screen("Damage claims", [
    topbar("Damage claims", back="AdminQueues"),
    items([{"title": "Sofa arm · $350", "sub": "Summerlin 3BR · filed Jun 2", "right": status("Open"), "href": "AdminClaim", "lead": iconbox("tool")},
           {"title": "Wall scuffs · $120", "sub": "Lake view 4BR · filed May 3", "right": status("Open"), "href": "AdminClaim", "lead": iconbox("tool")}]),
], nav=NAVQ), "admin", "Administrator", "Damage claims against deposits.", "P1",
    data="Claims", states="Empty", perm="Admin")

add("AdminTickets", "Support ticket management", screen("Tickets", [
    topbar("Support tickets", back="AdminQueues"),
    (lambda c: c[0])(chips("tk", ["Unassigned", "Mine", "Escalated"])),
    items([{"title": "ST-901 · Door code not working", "sub": "Tyler W. · urgent · 3 min", "right": status("Urgent"), "href": "AdminTicketAssign"},
           {"title": "ST-899 · Duplicate fee", "sub": "Marcus J. · 1 h", "right": status("Open"), "href": "AdminTicketAssign"},
           {"title": "ST-894 · Payout question", "sub": "Dana R. · 3 h", "right": status("Escalated"), "href": "AdminTicketAssign"}]),
], nav=NAVQ, controls=[chips("tk", ["Unassigned", "Mine", "Escalated"])[1]]), "admin", "Administrator", "Support queue with urgent first.", "P0",
    data="Tickets", states="Empty", perm="Support role")

add("AdminTicketAssign", "Support ticket assignment", screen("Assign ticket", [
    topbar("ST-901", back="AdminTickets"), hstack([status("Urgent"), status("Open")]),
    card('<div style="font-size: 14px; line-height: 1.5">"Door code isn\'t working, keypad flashes red."</div><div style="font-size: 12px; color: var(--pk-muted); margin-top: 6px">Tyler W. · Henderson 2BR</div>', pad="14px"),
    select("Assign to", ["Me", "Terry W.", "Rio M.", "Support team"]), select("Priority", ["Urgent", "High", "Normal"]),
    footer(button("Assign", "AdminTickets")),
]), "admin", "Administrator", "Assign and prioritize a ticket.", "P1",
    data="Ticket, staff", states="", perm="Support lead")

add("AdminDirectory", "Administrator directory", screen("Admins", [
    topbar("Administrators", back="AdminMore"),
    items([{"title": "Rio Mitchell", "sub": "Full admin · 2FA on", "right": pill("Owner", "accent"), "lead": avatar("RM")},
           {"title": "Terry Williams", "sub": "Full admin · 2FA on", "right": pill("Admin", "success"), "href": "AdminRoles", "lead": avatar("TW")},
           {"title": "Support agent", "sub": "Restricted · support only", "right": pill("Restricted", "muted"), "href": "AdminRestricted", "lead": avatar("SA")}]),
    button("Invite administrator", "AdminInvite", "secondary", "plus"),
]), "admin", "Administrator", "Who has admin access and at what level.", "P1",
    data="Admin users", states="", perm="Owner")

add("AdminInvite", "Invite administrator", screen("Invite admin", [
    topbar("Invite admin", back="AdminDirectory"),
    field("Work email", "agent@prokribs.example"), select("Role", ["Support agent (restricted)", "Verification reviewer", "Finance", "Full admin"]),
    rows([("Require 2FA", toggle(True)), ("Expires", "In 72 hours")]),
    footer(button("Send invite", "AdminDirectory"), note="New admins can't act until 2FA is set up"),
]), "admin", "Administrator", "Invite a staff member to the admin app.", "P1",
    data="Invite", states="", perm="Owner")

add("AdminRoles", "Administrator role management", screen("Admin roles", [
    topbar("Roles", back="AdminDirectory"),
    rows([("View users", "All roles"), ("Reveal contact details", "Full admin, with logged reason"), ("Approve verification", "Reviewer, Full admin"),
          ("Approve refunds", "Finance, Full admin"), ("Suspend accounts", "Full admin, second approver"), ("Manage admins", "Owner")]),
]), "admin", "Administrator", "What each admin role can do.", "P1",
    data="Role matrix", states="", perm="Owner")

add("AdminRestricted", "Restricted administrator view", screen("Restricted", [
    topbar("Support agent view", back="AdminDirectory"), pill("Restricted admin", "muted"),
    p("This is what a support agent sees."),
    items([{"title": "Support tickets", "sub": "Assigned to you", "href": "AdminTickets", "lead": iconbox("chat")},
           {"title": "User lookup", "sub": "Contact details masked", "href": "AdminUsers", "lead": iconbox("users")}]),
    card('<div style="display: flex; flex-direction: column; gap: 8px; font-size: 14px">' + "".join(f'<div style="display: flex; align-items: center; gap: 8px; color: var(--pk-muted)">{icon("lock", 16)}{t}</div>' for t in ("Money and refunds", "Suspensions", "Verification decisions", "Admin management")) + '</div>', pad="14px"),
    p("Locked areas are hidden in the app. The server must also block them.", 12),
]), "admin", "Restricted administrator", "Shows exactly what a restricted admin can and can't do.", "P1",
    data="Permissions", states="Unauthorized when deep-linking into locked areas", perm="Restricted admin")

add("AdminSecurityAlerts", "Security alerts", screen("Security alerts", [
    topbar("Security alerts", back="AdminMore"),
    items([{"title": "Login from new country", "sub": "Host account · Dana R. · 1 h", "right": status("Urgent"), "href": "AdminUserDetail", "lead": iconbox("alert", "danger")},
           {"title": "5 failed logins", "sub": "Athlete · locked 15 min", "right": status("Resolved"), "lead": iconbox("lock")},
           {"title": "Repeated access to others' listings", "sub": "Blocked 12 attempts · user U-3310", "right": status("Open"), "href": "AdminUserDetail", "lead": iconbox("ban", "warning")}]),
]), "admin", "Administrator", "Suspicious sign ins and blocked access attempts.", "P0",
    data="Security events", states="Empty", perm="Full admin")

add("AdminMore", "Admin more menu", screen("More", [
    topbar("More"),
    items([{"title": "Bookings", "href": "AdminBookings", "lead": iconbox("calendar")}, {"title": "Administrators", "href": "AdminDirectory", "lead": iconbox("users")},
           {"title": "Activity log", "href": "AdminAudit", "lead": iconbox("history")}, {"title": "Security alerts", "sub": "1 urgent", "href": "AdminSecurityAlerts", "lead": iconbox("alert", "danger")},
           {"title": "Restricted admin preview", "href": "AdminRestricted", "lead": iconbox("eye")}]),
    DESK,
], nav=NAVX), "admin", "Administrator", "Secondary admin areas.", "P1",
    data="", states="", perm="Admin")
