from kit2 import *
from reg import add

B = BOOKINGS["PK-1042"]
NAV = ("athlete", "Profile")

# Financial overview
add("FinOverview", "Financial overview", screen("Financial overview", [
    topbar("Money", back="Profile", right=f'<a href="Invoices.dc.html" aria-label="Invoices" style="width: 44px; height: 44px; border-radius: 12px; background: var(--pk-card); border: 1px solid var(--pk-line); display: flex; align-items: center; justify-content: center; color: var(--pk-text)">{icon("receipt", 20)}</a>'),
    card(f'<div style="display: flex; flex-direction: column; gap: 10px"><span style="font-size: 13px; color: var(--pk-muted)">Paid so far on {B.id}</span>'
         f'<span style="font: 800 34px Outfit, Inter, sans-serif">{money(B.due_today)} <span style="font: 500 15px Inter, sans-serif; color: var(--pk-muted)">of {money(B.total_stay)}</span></span>'
         f'{progress(26)}<div style="display: flex; justify-content: space-between; font-size: 12px; color: var(--pk-muted)"><span>Next: {money(B.recurring[0].charge)} on Mar 1</span><span>Deposit held {money(DEPOSIT)}</span></div></div>', pad="18px"),
    grid([stat(money(B.recurring[0].charge), "Due Mar 1", "accent", "UpcomingPayments"), stat("Visa 4242", "Autopay on", None, "Autopay"),
          stat(money(DEPOSIT), "Deposit held", "success", "DepositReturn"), stat("0", "Open refunds", None, "RefundStatus")]),
    section("Recent activity", "See all", "Transactions"),
    items([{"title": "Feb rent, fee and deposit", "sub": "Feb 1 · Visa 4242", "right": f'<span style="font-weight: 600">{money(B.due_today)}</span>{status("Paid")}', "href": "TransactionDetail", "lead": iconbox("card")},
           {"title": "Card hold released", "sub": "Jan 12 · Request PK-0998 declined", "right": f'<span style="font-weight: 600">{money(710000)}</span>{status("Released")}', "href": "Transactions", "lead": iconbox("refresh")}]),
    hstack([button("Payment schedule", "Payments", "secondary"), button("Payment methods", "PaymentMethods", "secondary")]),
], nav=NAV), "finance", "Athlete", "One place to see what has been paid, what is next and what is held.", "P0",
    data="Booking balances, next charge, deposit, autopay, recent transactions", states="Loading skeleton, empty (no bookings), error with retry", perm="Signed in athlete; own bookings only")

TX = [("Feb rent, fee and deposit", "Feb 1, 9:02 AM", money(B.due_today), "Paid", "card"),
      ("Card hold placed", "Jan 20, 4:02 PM", money(B.due_today), "Released", "lock"),
      ("Card hold released", "Jan 12", money(710000), "Released", "refresh"),
      ("Mar rent and fee", "Mar 1 (scheduled)", money(B.recurring[0].charge), "Scheduled", "calendar"),
      ("Apr rent and fee", "Apr 1 (scheduled)", money(B.recurring[1].charge), "Scheduled", "calendar")]
add("Transactions", "Transaction history", screen("Transaction history", [
    topbar("Transactions", back="FinOverview"),
    searchbar("Search transactions", "q"),
    (lambda c: c[0])(chips("f", ["All", "Paid", "Scheduled", "Refunds"])),
    '<sc-for list="{{rows}}" as="r" hint-placeholder-count="5">'
    f'<a href="TransactionDetail.dc.html" style="display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 14px; background: var(--pk-card); border: 1px solid var(--pk-line); color: var(--pk-text)">'
    f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 14px; font-weight: 600">{{{{r.t}}}}</span><span style="font-size: 12px; color: var(--pk-muted)">{{{{r.d}}}}</span></span>'
    f'<span style="display: flex; flex-direction: column; align-items: flex-end; gap: 4px"><span style="font-weight: 600">{{{{r.a}}}}</span><span style="font-size: 11px; font-weight: 600; color: {{{{r.c}}}}">{{{{r.s}}}}</span></span></a></sc-for>',
    '<sc-if value="{{none}}" hint-placeholder-val="{{ false }}">' + card(p("No transactions match. Try a different search or filter.", 14), pad="16px") + '</sc-if>',
], nav=NAV, controls=[chips("f", ["All", "Paid", "Scheduled", "Refunds"])[1]], js_vals=f"""
    const all = {json.dumps([dict(t=a, d=b, a=c, s=d) for a, b, c, d, e in TX])};
    const q = (s.q || '').toLowerCase(); const f = s.f ?? 0;
    const want = [null, 'Paid', 'Scheduled', 'Released'][f];
    const col = {{ Paid: 'var(--pk-success)', Scheduled: 'var(--pk-accent-text)', Released: 'var(--pk-accent-text)' }};
    const rows = all.filter((r) => (!want || r.s === want) && (!q || (r.t + r.d).toLowerCase().includes(q))).map((r) => Object.assign({{}}, r, {{ c: col[r.s] || 'var(--pk-muted)' }}));
    return {{ q: s.q || '', set_q: (e) => this.setState({{ q: e.target.value }}), rows, none: rows.length === 0 }};"""),
    "finance", "Athlete", "Every charge, hold, refund and scheduled payment, searchable and filterable.", "P0",
    data="Transactions with date, amount, status, method", states="Empty search result, loading, error", perm="Own transactions only")

add("TransactionDetail", "Transaction details", screen("Transaction details", [
    topbar("Transaction", back="Transactions"),
    card(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center">{status("Paid")}<span style="font: 800 36px Outfit, Inter, sans-serif">{money(B.due_today)}</span>'
         f'<span style="font-size: 13px; color: var(--pk-muted)">Feb 1, 2027 · 9:02 AM</span></div>', pad="20px"),
    rows([("First-period rent", money(B.first.rent)), ("Guest service fee (10%)", money(B.first.guest_fee)), ("Security deposit, refundable", money(DEPOSIT)),
          ("Taxes", "$0"), ("Charged to", "Visa 4242"), ("Booking", B.id, {"href": "BookingConfirmed"}), ("Reference", "TX-48213")]),
    hstack([button("View receipt", "ReceiptDetail", "secondary", "receipt"), button("Get help", "SupportNew", "secondary")]),
]), "finance", "Athlete", "Line-by-line breakdown of one charge with links to its receipt and booking.", "P1",
    data="Transaction lines, method, reference, booking id", states="Loading, not found", perm="Own transactions only")

rowsched = [{"title": f"{pp.due}", "sub": f"{pp.label} rent + fee", "right": f'<span style="font-weight: 600">{money(pp.charge)}</span>{status("Scheduled" if i == 0 else "Upcoming")}',
             "href": "RentReminder" if i == 0 else None, "lead": iconbox("calendar", "accent" if i == 0 else None)} for i, pp in enumerate(B.recurring)]
add("UpcomingPayments", "Upcoming payments", screen("Upcoming payments", [
    topbar("Upcoming", back="FinOverview"),
    card(f'<div style="display: flex; justify-content: space-between; align-items: center"><div><div style="font-size: 13px; color: var(--pk-muted)">Next charge</div>'
         f'<div style="font: 800 30px Outfit, Inter, sans-serif">{money(B.recurring[0].charge)}</div><div style="font-size: 13px; color: var(--pk-muted)">Mar 1 · Visa 4242</div></div>{status("Scheduled")}</div>', pad="18px"),
    items(rowsched),
    banner("Reminders", "We remind you 3 days before each charge. Change this in notification settings.", "accent", "bell"),
    button("Change autopay card", "Autopay", "secondary"),
], nav=NAV), "finance", "Athlete", "What will be charged next and when, across all stays.", "P0",
    data="Scheduled charges by date", states="Empty (nothing scheduled), loading", perm="Own bookings")

add("PaymentMethods", "Payment methods", screen("Payment methods", [
    topbar("Payment methods", back="FinOverview"),
    items([{"title": "Visa ending 4242", "sub": "Expires 08/29 · Default · Autopay", "right": status("Active"), "href": "EditPaymentMethod", "lead": iconbox("card", "accent")},
           {"title": "Apple Pay", "sub": "Used for one-time payments", "right": "", "href": "EditPaymentMethod", "lead": iconbox("phone")}]),
    button("Add payment method", "AddCard", "secondary", "plus"),
    banner("Card details stay with Stripe", "ProKribs only stores the last 4 digits and expiry so you can recognize your card.", "accent", "lock"),
], nav=NAV), "finance", "Athlete", "Manage saved cards and wallets used for rent and deposits.", "P0",
    data="Tokenized payment methods (brand, last4, expiry, default)", states="Empty (no methods), error", perm="Own methods")

sh, shc = sheet("rm", "Remove this card?", p("Visa 4242 pays your rent automatically. Add another card first, or autopay will stop and payments may fail.", 14), "Remove card", "PaymentMethods", True)
add("EditPaymentMethod", "Edit or remove payment method", screen("Edit payment method", [
    topbar("Visa ending 4242", back="PaymentMethods"),
    card(f'<div style="height: 150px; border-radius: 16px; background: linear-gradient(135deg, #1A6FC4, #268EF1 60%, #0A0B0D); color: #FFFFFF; padding: 18px; display: flex; flex-direction: column; justify-content: space-between">'
         f'<span style="font-weight: 700">VISA</span><span style="font: 600 20px Inter, sans-serif; letter-spacing: 3px">•••• 4242</span><span style="font-size: 12px">Marcus Johnson · 08/29</span></div>', pad="12px"),
    field("Expiration", "08 / 29"), field("Billing ZIP", "89135"),
    rows([("Default for rent", toggle(True)), ("Use for deposits", toggle(True))]),
    footer(button("Save changes", "PaymentMethods"), open_btn("rm", "Remove card", "ghost")),
], overlay=sh, controls=[shc]), "finance", "Athlete", "Update expiry or billing ZIP, set default, or remove a card with a confirmation.", "P1",
    data="Payment method", states="Confirmation required (remove), error", perm="Own methods")

at, atc = segtabs("ap", ["Autopay on", "Pay manually"])
add("Autopay", "Autopay settings", screen("Autopay settings", [
    topbar("Autopay", back="FinOverview"),
    at,
    panel("ap", 0, card(f'<div style="display: flex; flex-direction: column; gap: 10px">{kv("Card", "Visa 4242")}{kv("Charges on", "The due date of each period")}{kv("Reminder", "3 days before")}</div>', pad="16px")),
    panel("ap", 1, banner("You'll pay each period yourself", "We'll remind you 3 days before. Late payments follow the late payment policy.", "warning", "alert")),
    rows([("Late payment policy", pending(), {}), ("Retry if a charge fails", "Day 2 and day 4")]),
    footer(button("Save", "FinOverview")),
], controls=[atc]), "finance", "Athlete", "Choose automatic or manual payment and see what happens if a charge fails.", "P1",
    data="Autopay flag, default method", states="Saved success, error", perm="Own account")

INV = [("INV-2027-0201", "Feb 1", money(B.due_today), "Paid"), ("INV-2027-0301", "Mar 1", money(B.recurring[0].charge), "Due"),
       ("INV-2027-0401", "Apr 1", money(B.recurring[1].charge), "Upcoming"), ("INV-2027-0501", "May 1", money(B.recurring[2].charge), "Upcoming")]
add("Invoices", "Invoice history", screen("Invoice history", [
    topbar("Invoices", back="FinOverview"),
    items([{"title": n, "sub": f"{d} · {B.id}", "right": f'<span style="font-weight: 600">{a}</span>{status(s)}', "href": "InvoiceDetail"} for n, d, a, s in INV]),
    p("Invoices are created at the start of each period and match your payment schedule.", 13),
], nav=NAV), "finance", "Athlete", "One invoice per payment period, matching the schedule.", "P1",
    data="Invoices (number, date, amount, status)", states="Empty, loading", perm="Own invoices")

add("InvoiceDetail", "Invoice details", screen("Invoice details", [
    topbar("INV-2027-0301", back="Invoices"),
    hstack([status("Due"), '<span style="font-size: 13px; color: var(--pk-muted)">Due Mar 1, 2027</span>']),
    rows([("Rent, Mar 1 to Mar 31", money(B.recurring[0].rent)), ("Guest service fee (10%)", money(B.recurring[0].guest_fee)), ("Taxes", "$0"),
          ("Total due", f'<b style="color: var(--pk-text)">{money(B.recurring[0].charge)}</b>')]),
    rows([("Billed to", "Marcus Johnson"), ("Home", "Modern 3BR, Summerlin"), ("Host", "Dana R."), ("Booking", B.id, {"href": "ActiveStay"})]),
    footer(button(f"Pay {money(B.recurring[0].charge)} now", "PaymentConfirmation"), button("Download PDF", None, "secondary", "download"), note="Autopay will charge Visa 4242 on Mar 1 if unpaid"),
]), "finance", "Athlete", "Line items for one period with pay-now option.", "P1",
    data="Invoice lines and parties", states="Paid, due, overdue variants", perm="Own invoices")

shr, shrc = sheet("share", "Share receipt", grid([button("Download PDF", None, "secondary", "download"), button("Email", None, "secondary", "mail"), button("Share", None, "secondary", "share"), button("Print", None, "secondary", "doc")], 2), None)
add("ReceiptDetail", "Receipt details and share", screen("Receipt", [
    topbar("Receipt", back="TransactionDetail"),
    card(f'<div style="display: flex; flex-direction: column; gap: 12px"><img src="{{{{logo}}}}" alt="ProKribs" style="width: 112px; height: 28px">'
         f'<div style="font-size: 12px; color: var(--pk-muted)">Receipt RC-48213 · Feb 1, 2027</div><div style="height: 1px; background: var(--pk-divider)"></div>'
         f'{kv("First-period rent", money(B.first.rent))}{kv("Guest service fee", money(B.first.guest_fee))}{kv("Security deposit", money(DEPOSIT))}{kv("Taxes", "$0")}'
         f'<div style="height: 1px; background: var(--pk-divider)"></div>{kv("<b>Paid</b>", f"<b>{money(B.due_today)}</b>")}{kv("Method", "Visa 4242")}{kv("Booking", B.id)}</div>', pad="18px"),
    footer(open_btn("share", "Download or share", "primary", "share")),
], overlay=shr, controls=[shrc]), "finance", "Athlete", "A printable receipt with download, email and share options.", "P1",
    data="Receipt", states="Generating PDF, error", perm="Own receipts")

rr, rrc = segtabs("why", ["Overcharged", "Stay changed", "Other"])
add("RefundRequest", "Refund request", screen("Refund request", [
    topbar("Request a refund", back="TransactionDetail"),
    p("Tell us what happened. A person reviews every refund request."),
    select("Payment", [f"Feb 1 · {money(B.due_today)} · {B.id}", f"Mar 1 · {money(B.recurring[0].charge)}"]),
    rr,
    field("Amount you think is owed", "$600"),
    textarea("What happened", "I was charged the service fee twice for February.", h=80),
    footer(button("Submit request", "RefundStatus"), note="Refund eligibility follows the cancellation and refund policy, which is pending decision"),
], controls=[rrc]), "finance", "Athlete", "Ask for money back on a specific charge with a reason.", "P1",
    data="Refundable charges, reason, amount", states="Submitted success, validation errors", perm="Own charges")

add("RefundStatus", "Refund status", screen("Refund status", [
    topbar("Refund RF-1182", back="FinOverview"),
    card(f'<div style="display: flex; justify-content: space-between; align-items: center"><div><div style="font-size: 13px; color: var(--pk-muted)">Requested</div>'
         f'<div style="font: 800 30px Outfit, Inter, sans-serif">$600</div></div>{status("In progress")}</div>', pad="18px"),
    timeline([("Request received", "Feb 3", "done"), ("Reviewed by ProKribs", "Duplicate fee confirmed", "done"), ("Refund approved", "Feb 4", "done"),
              ("Sent to Visa 4242", "Bank posting time varies", "now")]),
    button("Message support about this", "SupportNew", "secondary"),
], nav=NAV), "finance", "Athlete", "Track a refund from request to bank.", "P1",
    data="Refund record and timeline", states="Pending, approved, rejected, completed", perm="Own refunds")

add("PaymentConfirmation", "Payment confirmation", screen("Payment confirmed", [
    state_screen("check", "success", "Payment received", f"{money(B.recurring[0].charge)} for Mar 1 to Mar 31 was paid with Visa 4242.",
                 rows([("Reference", "TX-48877"), ("Booking", B.id), ("Next payment", f"Apr 1 · {money(B.recurring[1].charge)}")])),
    footer(button("View receipt", "ReceiptDetail"), button("Back to money", "FinOverview", "secondary")),
]), "finance", "Athlete", "Clear success state after a manual payment.", "P1",
    data="Payment result", states="Success, failure (goes to failed payment)", perm="Own payment")
