from kit2 import *
from reg import add
from finance import prorate, pct, GUEST_FEE_BPS

P14 = prorate(600000, 14)
P15 = prorate(600000, 15)

B = BOOKINGS["PK-1042"]
B2 = BOOKINGS["PK-1057"]
NAV = ("athlete", "Trips")


def bk_head(stat_word, sub, kind="living"):
    return (card(f'<div style="display: flex; gap: 12px; align-items: center">{thumb(kind, 64)}<div style="flex: 1; display: flex; flex-direction: column; gap: 4px">'
                 f'<span style="font-weight: 600; font-size: 15px">{B.home}</span><span style="font-size: 12px; color: var(--pk-muted)">{B.dates} · {B.nights} nights</span>'
                 f'<span>{status(stat_word)} <span style="font-size: 12px; color: var(--pk-muted)">{sub}</span></span></div></div>', pad="12px"))


def nextstep(title, text, tone="accent"):
    return banner("Next: " + title, text, tone, "flag")


ST, STC = segtabs("tt", ["Upcoming", "Active", "Past"])
add("MyTrips", "My trips", screen("My trips", [
    topbar("Trips"), ST,
    panel("tt", 0, items([
        {"title": B.home, "sub": f"{B.dates} · {B.id}", "right": status("Confirmed"), "href": "Trip", "lead": thumb("living")},
        {"title": "Lake view 4BR", "sub": "Requested Jan 28 · waiting on host", "right": status("Pending"), "href": "Requested", "lead": thumb("pool")},
        {"title": "Desert modern 2BR", "sub": "Accepted · payment needed by Jan 31", "right": status("Due"), "href": "PaymentRequired", "lead": thumb("exterior")}])),
    panel("tt", 1, items([{"title": B.home, "sub": "Day 41 of 120 · next rent Mar 1", "right": status("Active"), "href": "ActiveStay", "lead": thumb("living")}])),
    panel("tt", 2, items([{"title": "Downtown loft", "sub": "Sep 1 to Nov 30, 2026", "right": status("Completed"), "href": "CompletedStay", "lead": thumb("bedroom")},
                          {"title": "Henderson 2BR", "sub": "Cancelled Aug 2026", "right": status("Cancelled"), "href": "CancelConfirmed", "lead": thumb("townhome")}])),
    button("Find a home", "Search", "secondary", "search"),
], nav=NAV, controls=[STC]), "booking", "Athlete", "All requests and stays grouped as upcoming, active and past.", "P0",
    data="Bookings with status and dates", states="Empty per tab, loading, error", perm="Own bookings")

add("BeforeRequest", "Before you request (policies)", screen("Before you request", [
    topbar("Before you request", back="Dates"),
    rows([("Capacity and stay", "4 guests · 3 bd · 31 night minimum", {"icon": "users"}), ("Pets", "1 dog under 50 lb, $0 pet fee", {"icon": "heart"}),
          ("House rules", "No parties · quiet after 10 PM", {"icon": "doc", "href": "ListingRules"}), ("Amenities", "Home gym, gated, garage", {"icon": "sparkle", "href": "Amenities"}),
          ("Cancellation terms", pending(), {"icon": "flag"})]),
    finsummary(),
    footer(button("Continue to review and pay", "Checkout"), note="Nothing is charged until the host accepts"),
]), "booking", "Athlete", "Shows capacity, pets, rules, amenities, cancellation terms and every fee before committing.", "P0",
    data="Listing policies, price quote", states="Quote loading, quote error", perm="Verified athlete to continue")

add("RequestDetails", "Booking request details", screen("Request details", [
    topbar("Request PK-1042", back="MyTrips"), bk_head("Pending", "Sent Jan 20, 4:02 PM"),
    timeline([("Request sent", "Card hold placed for " + money(B.due_today), "done"), ("Host reviewing", "23h 58m left to respond", "now"),
              ("Payment captured, address unlocks", "Only if accepted", "todo")]),
    finsummary(),
    footer(hstack([button("Message host", "Inbox", "secondary"), button("Withdraw", "CancelBooking", "secondary")])),
]), "booking", "Athlete", "Full detail of a sent request with timeline and the next step.", "P0",
    data="Booking request, hold amount, countdown", states="Pending, expired, declined", perm="Requesting athlete")

add("BookingAccepted", "Accepted booking", screen("Booking accepted", [
    topbar(close="MyTrips"), hero("check", "success"), h1("Dana accepted your request"),
    p(f"Your card was charged {money(B.due_today)} for the first period and deposit. Your stay is confirmed."),
    bk_head("Confirmed", "Accepted Jan 21"),
    nextstep("Sign your stay agreement", "Sign before move-in so your door code can unlock on time."),
    footer(button("Review and sign agreement", "LeaseReview"), button("View trip", "Trip", "secondary")),
]), "booking", "Athlete", "Moment the host accepts, with the signature as the next action.", "P0",
    data="Booking, charge result", states="Success; payment failed variant goes to Payment required", perm="Requesting athlete")

add("PaymentRequired", "Payment required", screen("Payment required", [
    topbar("Payment needed", back="MyTrips"), bk_head("Due", "Accepted · pay by Jan 31, 11:59 PM", "exterior"),
    banner("The card hold didn't go through", "Your bank declined the original hold. Pay now to keep this home. If unpaid by the deadline the booking is released.", "warning", "alert"),
    finsummary(),
    footer(button(f"Pay {money(B.due_today)} now", "PaymentConfirmation"), button("Use a different card", "PaymentMethods", "secondary")),
]), "booking", "Athlete", "Accepted booking waiting on payment, with deadline and amounts.", "P0",
    data="Booking, amount due today, deadline", states="Overdue, paid", perm="Requesting athlete")

add("BookingConfirmed", "Booking confirmed", screen("Booking confirmed", [
    state_screen("check", "success", "You're booked", f"{B.home}, {B.dates}. Confirmation {B.id}.",
                 rows([("Paid today", money(B.due_today)), ("Next payment", f"Mar 1 · {money(B.recurring[0].charge)}"), ("Address unlocks", "Jan 30, 3:00 PM")])),
    footer(button("Sign stay agreement", "LeaseReview"), button("Go to trip", "Trip", "secondary")),
]), "booking", "Athlete", "Success screen after payment with key dates.", "P0",
    data="Booking summary", states="Success", perm="Booking athlete")

add("ActiveStay", "Active stay", screen("Active stay", [
    topbar("Your stay"), bk_head("Active", "Day 41 of 120"),
    progress(34),
    grid([stat(money(B.recurring[0].charge), "Next rent Mar 1", "accent", "UpcomingPayments"), stat("0 of 2", "Strikes", "success", "HouseRules"),
          stat("1 open", "Maintenance", "warning", "MaintDashboard"), stat("79", "Nights left", None, "ExtendStay")]),
    items([{"title": "Check-in details", "sub": "Address, door code, Wi-Fi", "href": "CheckInDetails", "lead": iconbox("key")},
           {"title": "Stay agreement", "sub": "Signed Jan 22", "right": status("Signed"), "href": "LeaseOverview", "lead": iconbox("doc")},
           {"title": "Extend or change dates", "sub": "Ask the host", "href": "ExtendStay", "lead": iconbox("calendar")},
           {"title": "Traded or released?", "sub": "Start a relocation", "href": "RelocationDashboard", "lead": iconbox("plane")}]),
], nav=NAV), "booking", "Athlete", "Hub during the stay: rent, rules standing, maintenance and changes.", "P0",
    data="Active booking, next charge, strikes, open requests", states="Loading", perm="Booking athlete")

add("CompletedStay", "Completed stay", screen("Completed stay", [
    topbar("Downtown loft", back="MyTrips"),
    card(f'<div style="display: flex; gap: 12px; align-items: center">{thumb("bedroom", 64)}<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-weight: 600">Downtown loft</span>'
         f'<span style="font-size: 12px; color: var(--pk-muted)">Sep 1 to Nov 30, 2026 · 91 nights</span>{status("Completed")}</div></div>', pad="12px"),
    rows([("Total paid", "$19,550"), ("Deposit", "Returned Dec 4", {"tone": "success"}), ("Damage claims", "None"), ("Your review", "Not yet", {"href": "Review", "tone": "accent"})]),
    footer(button("Leave a review", "Review"), button("Book this home again", "Listing", "secondary"), button("Download receipts", "Invoices", "ghost")),
]), "booking", "Athlete", "Wrap-up of a finished stay: money, deposit, review.", "P1",
    data="Completed booking, totals", states="", perm="Booking athlete")

add("CancelBooking", "Cancel booking", screen("Cancel booking", [
    topbar("Cancel booking", back="Trip"), bk_head("Confirmed", "Move-in in 12 days"),
    banner("Before you cancel", "If you were traded or released, use relocation instead. It may have different terms.", "accent", "plane"),
    button("I was traded or released", "RelocationDashboard", "secondary"),
    rows([("Cancellation policy", pending()), ("Refund estimate", "See next step", {"href": "RefundEstimate"})]),
    footer(button("Continue", "CancelReason", "danger")),
]), "booking", "Athlete", "Start a cancellation and route trades or releases to relocation.", "P0",
    data="Booking, policy reference", states="Not cancellable (active stay) variant", perm="Booking athlete")

CR, CRC = segtabs("cr", ["Plans changed", "Found another home", "Other"])
add("CancelReason", "Cancellation reason", screen("Cancellation reason", [
    topbar("Why are you cancelling?", back="CancelBooking"), CR,
    textarea("Anything the host should know? (optional)", "", "Optional note", 90),
    p("Your reason is shared with ProKribs. The host only sees that the booking was cancelled.", 13),
    footer(button("See refund estimate", "RefundEstimate")),
], controls=[CRC]), "booking", "Athlete", "Capture why the stay is being cancelled.", "P1",
    data="Reason codes", states="Validation", perm="Booking athlete")

ce, cec = sheet("cc", "Cancel this booking?", p("This can't be undone. The home is released for other players.", 14), "Yes, cancel booking", "CancelConfirmed", True, "Keep my booking")
add("RefundEstimate", "Refund estimate", screen("Refund estimate", [
    topbar("Refund estimate", back="CancelReason"),
    banner("Estimate only", "The cancellation policy isn't final. This shows what's refunded under each possible rule, not a promise.", "warning", "alert"),
    rows([("Paid so far", money(B.due_today)), ("Security deposit", money(DEPOSIT) + " refundable", {"tone": "success"}),
          ("First-period rent and fee", pending()), ("Future periods", "Not charged", {"tone": "success"})]),
    footer(open_btn("cc", "Cancel booking", "danger"), button("Keep my booking", "Trip", "secondary")),
], overlay=ce, controls=[cec]), "booking", "Athlete", "Show what money comes back before confirming.", "P0",
    data="Payments to date, policy outcome", states="Confirmation required", perm="Booking athlete")

add("CancelConfirmed", "Cancellation confirmation", screen("Booking cancelled", [
    state_screen("close", "muted", "Booking cancelled", f"{B.id} is cancelled. We told the host. Refunds follow the policy once it's final.",
                 timeline([("Cancelled", "Today", "done"), ("Refund calculated", "Per cancellation policy", "now"), ("Refund sent", "To Visa 4242", "todo")])),
    footer(button("Find another home", "Search"), button("Back to trips", "MyTrips", "secondary")),
]), "booking", "Athlete", "Clear end state after cancelling.", "P0",
    data="Cancellation record", states="Success", perm="Booking athlete")

cal, calc = calendar("May 2027", 6, 31, "nd", default=31, booked=range(1, 31))
add("ChangeDates", "Change booking dates", screen("Change dates", [
    topbar("Change dates", back="Trip"), p("Pick a new move-out date. The host has 24 hours to approve."),
    cal,
    card(kv("Current move-out", "May 31") + '<div style="height: 8px"></div>' + kv("New move-out", "Tap a date") + '<div style="height: 8px"></div>' + kv("Price change", "Recalculated by host approval"), pad="14px"),
    footer(button("Send date change", "ExtensionApproved")),
], controls=[calc]), "booking", "Athlete", "Request different dates on a confirmed booking.", "P1",
    data="Availability, current dates", states="Unavailable dates, pending approval", perm="Booking athlete")

ex, exc = segtabs("ex", ["+2 weeks", "+1 month", "Playoffs"])
add("ExtendStay", "Extend stay", screen("Extend your stay", [
    topbar("Extend stay", back="ActiveStay"), p("Your team made the playoffs? Ask to stay longer. The home is free until Jul 15."), ex,
    panel("ex", 0, rows([("New move-out", "Jun 14"), ("Extra nights", "14"), ("Final partial payment", money(P14 + pct(P14, GUEST_FEE_BPS), True) + " incl. fee", {"sub": "Proration method pending decision"})])),
    panel("ex", 1, rows([("New move-out", "Jun 30"), ("Extra nights", "30"), ("Added period", "$6,600 incl. fee")])),
    panel("ex", 2, rows([("New move-out", "Jul 15"), ("Extra nights", "45"), ("Added", "$6,600 + " + money(P15 + pct(P15, GUEST_FEE_BPS), True), {"sub": "1 full period + 15 night partial · proration pending decision"})])),
    p("This sends a lease extension request. The host approves or declines within 24 hours.", 13),
    footer(button("Request extension", "ExtensionApproved")),
], controls=[exc]), "booking", "Athlete", "Request a longer stay, also used for playoff runs; creates a lease extension request.", "P1",
    data="Availability after move-out, price for added nights", states="Not available, pending, approved, declined", perm="Booking athlete")

add("DisputedBooking", "Disputed booking", screen("Disputed booking", [
    topbar("Dispute DP-0217", back="MyTrips"), bk_head("Disputed", "Opened Jun 2"),
    timeline([("Host filed damage claim", "$350 for sofa arm", "done"), ("Your response", "Submitted with move-out photos", "done"),
              ("ProKribs review", "A person compares both sides", "now"), ("Decision", "Both sides notified", "todo")]),
    rows([("Amount in question", "$350 of $500 deposit"), ("Your evidence", "18 move-out photos", {"href": "MoveOut"})]),
    footer(button("Add more evidence", "DocumentUpload", "secondary"), button("Message ProKribs", "SupportNew", "ghost")),
]), "booking", "Athlete", "Follow a disputed booking to a decision.", "P1",
    data="Dispute record, evidence", states="Open, decided", perm="Parties to the booking")
