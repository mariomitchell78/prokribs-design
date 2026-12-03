from kit2 import *
from reg import add

B = BOOKINGS["PK-1042"]
NAV = ("athlete", "Inbox")

CT, CTC = chips("cv", ["All", "Hosts", "Support", "Team"])
add("Conversations", "Conversations", screen("Inbox", [
    topbar("Inbox", right=f'<a href="NotificationCenter.dc.html" aria-label="Notifications" style="color: var(--pk-text)">{icon("bell", 22)}</a>'),
    searchbar("Search messages", "q"), CT,
    '<sc-for list="{{rows}}" as="r" hint-placeholder-count="4"><a href="{{r.href}}" style="display: flex; gap: 12px; align-items: center; padding: 12px 14px; border-radius: 14px; background: var(--pk-card); border: 1px solid var(--pk-line); color: var(--pk-text)">'
    '<span style="width: 40px; height: 40px; border-radius: 50%; background: {{r.bg}}; color: {{r.fg}}; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 13px; flex-shrink: 0">{{r.i}}</span>'
    '<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 3px"><span style="display: flex; justify-content: space-between; gap: 8px"><span style="font-weight: 600; font-size: 14px">{{r.n}}</span><span style="font-size: 11px; color: var(--pk-muted)">{{r.t}}</span></span>'
    '<span style="font-size: 13px; color: var(--pk-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{r.m}}</span></span>'
    '<span style="width: 8px; height: 8px; border-radius: 50%; background: {{r.dot}}; flex-shrink: 0"></span></a></sc-for>'
    '<sc-if value="{{none}}"><div style="text-align: center; padding: 30px 10px; color: var(--pk-muted); font-size: 14px">No conversations match.</div></sc-if>',
], nav=NAV, controls=[CTC], js_vals="""
    const all = [
      { i: 'DR', n: 'Dana R. · Summerlin 3BR', m: 'Absolutely. The gym is yours to use.', t: '2 min', c: 1, href: 'Inbox.dc.html', u: 1 },
      { i: 'PK', n: 'ProKribs Support · ST-899', m: 'We found the duplicate fee and started a refund.', t: '1 h', c: 2, href: 'SupportTicket.dc.html', u: 1 },
      { i: 'JL', n: 'Jordan Lee · Sentinels housing', m: 'Your move-in day is confirmed for Feb 1.', t: 'Mon', c: 3, href: 'Inbox.dc.html', u: 0 },
      { i: 'CP', n: 'Chris P. · Lake view 4BR', m: 'Photo: pool_gate.jpg', t: 'Jan 18', c: 1, href: 'AttachmentPreview.dc.html', u: 0 } ];
    const q = (s.q || '').toLowerCase(); const f = s.cv_i ?? 0;
    const rows = all.filter((r) => (f === 0 || r.c === f) && (!q || (r.n + r.m).toLowerCase().includes(q)))
      .map((r) => Object.assign({}, r, { bg: r.c === 2 ? 'var(--pk-accent)' : 'var(--pk-fill)', fg: r.c === 2 ? 'var(--pk-on-accent)' : 'var(--pk-text)', dot: r.u ? 'var(--pk-accent)' : 'transparent' }));
    return { q: s.q || '', set_q: (e) => this.setState({ q: e.target.value }), rows, none: rows.length === 0 };"""),
    "comms", "All roles", "Every conversation with hosts, support and team staff, searchable.", "P0",
    data="Threads with last message and unread state", states="Empty, no results, loading, offline", perm="Participants only")

NT, NTC = segtabs("nt", ["All", "Bookings", "Money", "Account"])
def n(ic, t, s, href, tone=None):
    return {"title": t, "sub": s, "href": href, "lead": iconbox(ic, tone)}
add("NotificationCenter", "Notification center", screen("Notifications", [
    topbar("Notifications", back="Conversations", right=f'<a href="NotificationPrefs.dc.html" aria-label="Settings" style="color: var(--pk-text)">{icon("settings", 22)}</a>'), NT,
    panel("nt", 0, items([n("calendar", "Dana accepted your request", "Pay to confirm · 2 min", "PaymentRequired", "accent"), n("card", f"{money(B.recurring[0].charge)} due Mar 1", "Autopay is on · 1 h", "UpcomingPayments"),
                          n("doc", "Sign your stay agreement", "Needed before move-in · Yesterday", "LeaseOverview", "warning"), n("shield", "New sign in on iPad", "Las Vegas, NV · Jan 20", "NewSignInAlert")])),
    panel("nt", 1, items([n("calendar", "Dana accepted your request", "Pay to confirm · 2 min", "PaymentRequired", "accent"), n("key", "Move-in details are ready", "Unlocks 24 h before · Jan 30", "CheckInDetails")])),
    panel("nt", 2, items([n("card", f"{money(B.recurring[0].charge)} due Mar 1", "Autopay is on · 1 h", "UpcomingPayments"), n("receipt", "Receipt for TX-48213", money(B.due_today) + " · Jan 22", "ReceiptDetail")])),
    panel("nt", 3, items([n("shield", "New sign in on iPad", "Las Vegas, NV · Jan 20", "NewSignInAlert"), n("doc", "Terms updated", "Review what changed · Jan 2", "NotificationDetail")])),
], nav=NAV, controls=[NTC]), "comms", "All roles", "All alerts grouped into categories, each linking to the screen it is about.", "P0",
    data="Notifications with category and target", states="Empty per tab", perm="Own notifications")

add("NotificationDetail", "Notification detail", screen("Notification", [
    topbar(close="NotificationCenter"), hero("doc", "accent"), h1("We updated the Terms of Service"),
    p("Version 1.1 takes effect Feb 1, 2027. You'll be asked to accept it the next time you book."),
    rows([("What changed", "Cancellation wording, clearer fees"), ("Effective", "Feb 1, 2027"), ("Sent", "Jan 2, 2027")]),
    demo_note("Example notice. Final terms come from counsel."),
    footer(button("Read the update", "PolicyUpdate"), button("Back to notifications", "NotificationCenter", "secondary")),
]), "comms", "All roles", "Full text of a notification that needs more than one line.", "P2",
    data="Notification body", states="", perm="Recipient")

add("NotificationPrefs", "Notification preferences", screen("Notification settings", [
    topbar("Notifications", back="Profile"),
    p("Choose how we reach you for each kind of update."),
    rows([("Booking updates", "Push, email"), ("Messages", "Push"), ("Payments and receipts", f'{pill("Always on", "muted")}'), ("Security alerts", f'{pill("Always on", "muted")}'),
          ("Maintenance updates", "Push, SMS"), ("Price drops on saved homes", toggle(True)), ("ProKribs news", toggle(False))]),
    rows([("Quiet hours", "10 PM to 7 AM"), ("Game day mode", toggle(True))]),
    p("Game day mode holds non-urgent alerts until after your game.", 12),
]), "comms", "All roles", "Channel choices per alert type, with security and payments locked on.", "P1",
    data="Notification settings", states="Push permission off", perm="Own account")

add("AttachmentPreview", "Attachment preview", screen("Attachment", [
    topbar("pool_gate.jpg", back="Conversations"),
    art("pool", 300, 16, "Pool gate latch"),
    rows([("From", "Chris P."), ("Sent", "Jan 18, 2027"), ("Size", "1.8 MB")]),
    banner("Shared securely", "Files in chats are scanned and only visible to this conversation.", "accent", "lock"),
    hstack([button("Save", None, "secondary", "download"), button("Report", "ReportUser", "secondary", "flag")]),
]), "comms", "All roles", "View a photo or file sent in a chat.", "P2",
    data="Attachment file", states="Loading, blocked file type, scan failed", perm="Thread participants")

TP, TPC = chips("st", ["Booking", "Payment", "Home issue", "Account", "Other"])
add("SupportNew", "New support request", screen("New request", [
    topbar("Get help", back="Support"),
    p("What is this about?"), TP,
    select("Booking", [f"{B.id} · {B.home}", "PK-0871 · Downtown loft", "Not about a booking"]),
    textarea("Tell us what happened", "", "A few sentences is enough", 100),
    photos(0, add=1, h=72),
    banner("Home emergency?", "Call 911 first for anything dangerous. For lockouts or no water, use Urgent home issue.", "warning", "alert"),
    footer(button("Send request", "SupportTicket")),
], controls=[TPC]), "comms", "All roles", "Open a support ticket tied to a booking.", "P0",
    data="Ticket topic, booking, message, photos", states="Sending, failed", perm="Signed in users")

add("SupportHistory", "Support history", screen("Support history", [
    topbar("Your requests", back="Support"),
    items([{"title": "ST-899 · Duplicate fee", "sub": "Opened Jan 22 · refund in progress", "right": status("Open"), "href": "SupportTicket", "lead": iconbox("card")},
           {"title": "ST-812 · Wi-Fi password", "sub": "Closed Dec 3, 2026", "right": status("Resolved"), "href": "SupportTicket", "lead": iconbox("wifi")},
           {"title": "ST-640 · Verification help", "sub": "Closed Oct 22, 2026", "right": status("Resolved"), "href": "SupportTicket", "lead": iconbox("shield")}]),
    button("New request", "SupportNew", "secondary", "plus"),
]), "comms", "All roles", "Past and open support requests.", "P1",
    data="Tickets", states="Empty", perm="Own tickets")

add("SupportTicket", "Support ticket", screen("ST-899", [
    topbar("ST-899", back="SupportHistory"), hstack([status("Open"), pill("Payment", "muted")]),
    timeline([("You reported a duplicate fee", "Jan 22 · 8:02 PM", "done"), ("Terry from ProKribs replied", "Found the duplicate, refund requested", "done"),
              ("Refund approval", "Reviewing", "now"), ("Money back", "Usually a few business days after approval", "todo")]),
    card('<div style="font-size: 14px; line-height: 1.5">"Hi Marcus, I see two guest fees on TX-48213. I started a $600 refund."</div><div style="font-size: 12px; color: var(--pk-muted); margin-top: 6px">Terry W. · ProKribs</div>', pad="14px"),
    field("Reply", "", placeholder="Write a reply"),
    footer(button("Send reply", "SupportTicket"), button("Escalate", "Escalation", "ghost"), note="Refund status is also in Money · Refunds"),
]), "comms", "All roles", "One ticket with its history and replies.", "P1",
    data="Ticket thread", states="Open, waiting on you, resolved, reopened", perm="Ticket owner and support staff")

add("Escalation", "Escalation", screen("Escalate", [
    topbar("Escalate ST-899", back="SupportTicket"),
    p("A senior team member will review this ticket. Tell us why it needs more attention."),
    choices(["It's taking too long", "The answer didn't fix it", "It affects my move-in", "Something else"], 2),
    textarea("Anything else", "", "Optional", 70),
    rows([("Review time", pending())]),
    footer(button("Escalate ticket", "SupportHistory")),
]), "comms", "All roles", "Raise a ticket to a senior reviewer.", "P2",
    data="Escalation reason", states="", perm="Ticket owner")

MP, MPC = segtabs("mp", ["Direct", "Mediated"])
add("MessagingPolicy", "Messaging mode (decision preview)", screen("Messaging mode", [
    topbar("Messaging mode", back="Conversations"), pending("Business decision pending"),
    p("Two ways host and athlete messaging could work. Toggle to compare."), MP,
    panel("mp", 0, card(bullets(["Athlete and host message each other directly in the app", "Contact details stay hidden until the booking is confirmed", "ProKribs can step in when either side asks"]), pad="14px")),
    panel("mp", 1, card(bullets(["Every message goes through a ProKribs concierge", "Host never sees athlete identity before acceptance", "Slower replies, more privacy"]), pad="14px")),
    p("Both use the same Inbox screens, so either choice works without redesign.", 12),
], controls=[MPC]), "comms", "Product team", "Shows both messaging policies so the team can choose.", "P1", scope="Decision",
    data="", states="", perm="Internal preview")
