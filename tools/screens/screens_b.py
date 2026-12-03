from kit import *
from screens_a import add

# ---------- Row 10: Search details ----------
add("Filters", "43 Filters", page("Filters", "\n".join([
    topbar("Filters", close="Search", right='<a href="Filters.dc.html" style="font-size: 14px; font-weight: 600">Reset</a>'),
    select("City", ["Las Vegas, NV (12 homes)", "Henderson, NV (5 homes)", "Phoenix, AZ (8 homes)", "Los Angeles, CA (21 homes)"]),
    label("Monthly price"),
    '<div style="display: flex; flex-direction: column; gap: 10px"><div style="position: relative; height: 24px"><div style="position: absolute; left: 0; right: 0; top: 10px; height: 4px; border-radius: 2px; background: var(--pk-fill)"></div><div style="position: absolute; left: 15%; right: 30%; top: 10px; height: 4px; border-radius: 2px; background: var(--pk-accent)"></div><div style="position: absolute; left: calc(15% - 12px); top: 0; width: 24px; height: 24px; border-radius: 50%; background: var(--pk-text)"></div><div style="position: absolute; right: calc(30% - 12px); top: 0; width: 24px; height: 24px; border-radius: 50%; background: var(--pk-text)"></div></div><div style="display: flex; justify-content: space-between; font-size: 13px; color: var(--pk-muted)"><span>$3,000</span><span>$8,000</span></div></div>',
    label("Max commute to facility"),
    choices(["15 min", "25 min", "40 min", "Any"], 1, 4).replace("padding: 12px 14px", "padding: 10px 8px"),
    label("Bedrooms"),
    choices(["1+", "2+", "3+", "4+"], 2, 4).replace("padding: 12px 14px", "padding: 10px 8px"),
    label("Must have"),
    '<div style="display: flex; flex-wrap: wrap; gap: 8px">' + "".join(
        f'<button type="button" style="height: 38px; padding: 0 14px; border-radius: 999px; border: {"2px solid var(--pk-accent)" if on else "1px solid var(--pk-line)"}; background: {"var(--pk-accent-soft)" if on else "var(--pk-card)"}; color: var(--pk-text); font: 500 13px Inter, sans-serif">{t}</button>'
        for t, on in [("Home gym", True), ("Gated", True), ("Pets OK", False), ("Pool", False), ("Garage", False), ("Blackout rooms", True)]) + '</div>',
    footer(button("Show 7 homes", "Search"), note="Every home is 31 nights minimum"),
])))

add("NoResults", "44 No homes found", page("No homes found", "\n".join([
    topbar("Search", back="Search"),
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 14px">',
    hero("search", "muted", 80),
    h1("No homes match yet", 26),
    p("Nothing in Henderson fits a 15 minute commute and 4+ bedrooms for Feb 1 to May 31."),
    '</div>',
    label("Try"),
    rows([("Widen the commute to 25 min", "+6 homes", {"href": "Filters", "tone": "accent"}),
          ("Include Las Vegas and Summerlin", "+12 homes", {"href": "Search", "tone": "accent"}),
          ("Get an alert when one is listed", "", {"href": "Notifications"})]),
    '<div style="flex: 1"></div>',
])))

add("PhotosLocked", "45 Photos locked until approved", page("Photos locked", "\n".join([
    '<div style="height: 260px; margin: -56px -20px 0; position: relative; background: var(--pk-card2); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; text-align: center; padding: 0 40px">'
    f'<a href="Search.dc.html" aria-label="Back" style="position: absolute; left: 16px; top: 52px; width: 44px; height: 44px; border-radius: 50%; background: var(--pk-overlay); display: flex; align-items: center; justify-content: center; color: var(--pk-text)">{icon("back")}</a>'
    f'<div style="color: var(--pk-muted)">{icon("lock", 32)}</div><div style="font-weight: 600">Photos are for verified members</div>'
    '<div style="font-size: 13px; color: var(--pk-muted)">They unlock as soon as your account is approved</div></div>',
    h1("Modern 3BR with home gym", 26),
    p("Summerlin, Las Vegas · 3 bd · 2.5 ba"),
    '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(
        f'<div style="padding: 12px 10px; border-radius: 14px; background: var(--pk-card); border: 1px solid var(--pk-line)"><div style="font-size: 18px; font-weight: 700">{a}</div><div style="font-size: 11px; color: var(--pk-muted)">{b}</div></div>'
        for a, b in [("14 min", "Practice facility"), ("22 min", "Arena"), ("18 min", "Airport")]) + '</div>',
    banner("Your approval is in progress", "Phone, email and ID are done. We're checking your playing status.", "accent", "shield"),
    footer(button("Save this home", None, "secondary"), button("Check approval status", "UnderReview")),
])))

add("CheckInDetails", "46 Check-in details unlocked", page("Check-in details", "\n".join([
    topbar("Check-in details", back="Trip"),
    banner("Unlocked 48 hours before move-in", "Only you and the people on your booking can see this.", "success", "lock"),
    rows([("Address", "1234 Example Ridge Dr<br>Las Vegas, NV 89135", {"icon": "home"}),
          ("Door code", '<span style="font: 800 22px Outfit, Inter, sans-serif; color: var(--pk-text); letter-spacing: 4px">4 8 1 9</span>', {"icon": "key", "sub": "Works from Feb 1, 3:00 PM"}),
          ("Wi-Fi", "ExampleHome_5G<br>••••••••", {"icon": "wifi"}),
          ("Parking", "Garage, 2 spots", {"icon": "car"})]),
    label("Before you arrive"),
    bullets(["Gate code is the same as the door code", "Trash goes out Tuesday night", "Thermostat is set to 70, change it any time"]),
    footer(button("Get directions", None), button("Start move-in checklist", "MoveIn", "secondary")),
])))

# ---------- Row 11: Payments ----------
add("AddCard", "47 Add a card", page("Add a card", "\n".join([
    topbar("Payment method", back="Checkout"),
    '<button type="button" style="display: flex; align-items: center; justify-content: center; gap: 8px; height: 54px; border-radius: 14px; border: 0; background: var(--pk-text); color: var(--pk-bg); font: 700 16px Inter, sans-serif">Pay with Apple Pay</button>',
    '<div style="display: flex; align-items: center; gap: 12px; color: var(--pk-muted); font-size: 12px"><div style="flex: 1; height: 1px; background: var(--pk-line)"></div>or enter a card<div style="flex: 1; height: 1px; background: var(--pk-line)"></div></div>',
    field("Card number", "4242 4242 4242 4242"),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">' + field("Expires", "08 / 29") + field("CVC", "•••") + '</div>',
    field("ZIP code", "89135"),
    '<label style="display: flex; align-items: center; gap: 10px; font-size: 14px"><input type="checkbox" checked style="width: 20px; height: 20px; accent-color: #268EF1">Use this card for monthly rent</label>',
    footer(button("Save card", "Checkout"), note=icon("lock", 14, "var(--pk-muted)") + " Card details go straight to Stripe. ProKribs never sees them."),
])))

add("RequestDeclined", "48 Request declined", page("Request declined", "\n".join([
    topbar(close="Home"),
    hero("close", "muted"),
    h1("Dana couldn't host this stay"),
    p("Your request for Feb 1 to May 31 was declined. The $7,100 hold on your card has been released. Your bank may take a few days to show it."),
    card(f'<div style="font-size: 12px; color: var(--pk-muted); margin-bottom: 4px">Reason from host</div><div style="font-size: 14px; line-height: 1.5">Dates overlap with a family visit in March.</div>', pad="16px"),
    label("Similar homes for your dates"),
    rows([("Quiet 2BR townhome", "$4,200 / mo", {"href": "Listing", "sub": "Henderson · 19 min"}),
          ("Lake view 4BR", "$7,500 / mo", {"href": "Listing", "sub": "Summerlin · 16 min"})]),
    footer(button("Keep searching", "Search")),
])))

add("RequestExpired", "49 Request expired", page("Request expired", "\n".join([
    topbar(close="Home"),
    hero("clock", "warning"),
    h1("The host didn't respond in time"),
    p("Hosts have 24 hours to answer. This request expired, so nothing was charged and the hold on your card is released."),
    timeline([("Request sent", "Jan 10, 4:02 PM", "done"), ("24 hours passed", "No answer from host", "done"),
              ("Hold released", "$7,100 back on Visa 4242", "done")]),
    banner("This counts against the host", "Hosts who let requests expire show lower in search.", "accent", "flag"),
    footer(button("Request again", "Checkout"), button("See similar homes", "Search", "secondary")),
])))

add("RentReminder", "50 Rent reminder", page("Rent reminder", "\n".join([
    topbar("Upcoming payment", back="Payments"),
    card(f'<div style="display: flex; flex-direction: column; gap: 6px; align-items: flex-start">{pill("Due in 3 days", "accent")}<div style="font: 800 40px Outfit, Inter, sans-serif; margin-top: 6px">$6,600</div><div style="font-size: 14px; color: var(--pk-muted)">Mar 1 · Month 2 rent + service fee</div></div>', pad="20px"),
    rows([("Rent", "$6,000"), ("Service fee (10%)", "$600"), ("Charged to", "Visa 4242", {"href": "AddCard"})]),
    p("We charge your saved card automatically. Make sure it has funds or switch cards before Mar 1.", 13),
    footer(button("Looks good", "Payments"), button("Change card", "AddCard", "secondary")),
])))

add("PaymentFailed", "51 Payment didn't go through", page("Payment failed", "\n".join([
    topbar(close="Trip"),
    hero("alert", "danger"),
    h1("Your rent payment didn't go through"),
    p("Visa 4242 was declined for $6,600 on Mar 1. Your stay is not affected yet."),
    timeline([("Payment declined", "Mar 1, 9:00 AM", "done"), ("Update your card", "We'll retry right away", "now"),
              ("Automatic retry", "Mar 3, then Mar 5", "todo"), ("Host and ProKribs notified", "If unpaid after Mar 6", "todo")]),
    footer(button("Update payment method", "AddCard"), button("Talk to support", "Support", "secondary")),
])))

add("DepositReturn", "52 Deposit return", page("Deposit return", "\n".join([
    topbar("Your deposit", back="Payments"),
    card(f'<div style="display: flex; justify-content: space-between; align-items: center"><div><div style="font-size: 13px; color: var(--pk-muted)">Security deposit</div><div style="font: 800 34px Outfit, Inter, sans-serif">$500</div></div>{pill("Returning", "success")}</div>', pad="20px"),
    timeline([("Moved out", "May 31", "done"), ("Move-out checklist submitted", "18 photos, matches move-in", "done"),
              ("Host review window", "No claim filed by Jun 7", "done"), ("Refund sent", "To Visa 4242 · arrives in [X] business days", "now")]),
    banner("Why it went smoothly", "Your move-in and move-out photos matched, so there was nothing to dispute.", "success", "camera"),
    footer(button("Done", "Trip")),
])))

# ---------- Row 12: Athlete extras ----------
add("EarlyExit", "53 Traded or released", page("Traded or released", "\n".join([
    topbar("Traded or released", back="Support"),
    p("Sorry for the sudden move. Tell us what happened and we'll end your stay early under the trade or release policy."),
    label("What happened"),
    choices([("I was traded", "Moving to a new team"), ("I was released or waived", ""), ("Injury or other team decision", "")], 0),
    field("Last night in the home", "Mar 22, 2027"),
    f'<button type="button" style="display: flex; align-items: center; gap: 12px; padding: 14px; border-radius: 14px; background: var(--pk-card); border: 1px dashed var(--pk-line); color: var(--pk-text); text-align: left; font: 500 14px Inter, sans-serif">{icon("upload", 22, "var(--pk-accent-text)")}<span style="display: flex; flex-direction: column; gap: 2px">Add proof<span style="font-size: 12px; color: var(--pk-muted)">Team or league notice, or an agent letter</span></span></button>',
    banner("Notice and fees", "[Notice period and any fees, pending business decision]. You won't be charged for months after your move-out.", "warning", "doc"),
    footer(button("Review early move-out", "EarlyExitConfirm")),
])))

add("EarlyExitConfirm", "54 Early move-out confirmed", page("Early move-out", "\n".join([
    topbar(close="Trip"),
    hero("swap", "success"),
    h1("Early move-out requested"),
    p("We let Dana know. Good luck with the new team."),
    rows([("New move-out date", "Mar 22, 2027"), ("Remaining charges", "Mar rent only", {"tone": "success"}),
          ("Apr and May rent", "Canceled", {"tone": "success"})]),
    timeline([("Request sent", "Today", "done"), ("Proof reviewed by ProKribs", "Usually within 1 day", "now"),
              ("Move-out checklist", "On your last day", "todo")]),
    footer(button("Find a home in my new city", "Search"), button("Back to trip", "Trip", "secondary")),
])))

add("UrgentIssue", "55 Report an urgent issue", page("Urgent issue", "\n".join([
    topbar("Urgent issue", back="Support"),
    banner("Emergency?", "Call 911 first for fire, gas leaks or anyone hurt.", "danger", "alert"),
    label("What's wrong"),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">' + "".join(
        f'<button type="button" style="display: flex; flex-direction: column; align-items: flex-start; gap: 8px; padding: 14px; border-radius: 14px; border: {"2px solid var(--pk-accent)" if i == 0 else "1px solid var(--pk-line)"}; background: var(--pk-card); color: var(--pk-text); font: 600 14px Inter, sans-serif">{icon(ic, 22, "var(--pk-accent-text)")}{t}</button>'
        for i, (ic, t) in enumerate([("key", "Locked out"), ("water", "Water or leak"), ("bolt", "No power"), ("wrench", "Something broke")])) + '</div>',
    photos(2, 1, 84),
    textarea("Details", "Door code isn't working, keypad flashes red.", h=72),
    footer(button("Call ProKribs now", None, "primary", "phone"), button("Send report", "Inbox", "secondary"), note="Average answer time: under 2 minutes"),
])))

add("StrikeNotice", "56 Strike notice", page("Strike notice", "\n".join([
    topbar(close="Trip"),
    hero("flag", "warning"),
    h1("You received a strike"),
    p("Strikes are for breaking house rules or the Community Standards. 2 strikes can end a stay and pause your account."),
    card(f'<div style="display: flex; flex-direction: column; gap: 10px"><div style="display: flex; justify-content: space-between"><span style="font-size: 13px; color: var(--pk-muted)">Strike 1 of 2</span><span style="font-size: 13px; color: var(--pk-muted)">Mar 14</span></div><div style="font-size: 15px; font-weight: 600">Party over the guest limit</div><div style="font-size: 14px; line-height: 1.5; color: var(--pk-muted)">The host reported 20+ guests on Mar 13. The listing allows 4 overnight guests.</div></div>', pad="16px"),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px"><div style="height: 8px; border-radius: 4px; background: var(--pk-warning)"></div><div style="height: 8px; border-radius: 4px; background: var(--pk-fill)"></div></div>',
    footer(button("Appeal this strike", "Contact", "secondary"), button("Read the house rules", "HouseRules", "ghost"), note="Appeals are reviewed by a person within 2 days"),
])))

add("HouseRules", "57 House rules and strikes", page("House rules", "\n".join([
    topbar("House rules", back="Support"),
    p("Every stay follows the Community Standards plus the host's own rules."),
    label("What leads to a strike"),
    rows([("Going over the guest limit", "", {"icon": "team"}), ("Damage that isn't reported", "", {"icon": "wrench"}),
          ("Smoking or pets where not allowed", "", {"icon": "home"}), ("Asking to pay outside ProKribs", "", {"icon": "card"})]),
    label("What happens"),
    timeline([("Strike 1", "A warning and a note on your account", "now"), ("Strike 2", "The stay can end with 72 hours notice", "now"),
              ("Account review", "Booking paused while we review", "now")]),
    footer(button("Got it", "Trip")),
])))

add("MoveOut", "58 Move-out checklist", page("Move-out checklist", "\n".join([
    topbar("Move-out checklist", back="Trip"),
    p("Photograph each room before you leave. We compare them with your move-in photos to return your deposit."),
    '<div style="display: flex; justify-content: space-between; font-size: 13px"><span>4 of 6 rooms</span><span style="color: var(--pk-muted)">Due May 31, 11:00 AM</span></div>',
    '<div style="height: 8px; border-radius: 4px; background: var(--pk-fill); overflow: hidden"><div style="width: 66%; height: 8px; background: var(--pk-accent)"></div></div>',
    rows([("Living room", "Done", {"tone": "success", "sub": "4 photos · matches move-in"}), ("Kitchen", "Done", {"tone": "success", "sub": "5 photos · matches move-in"}),
          ("Primary bedroom", "Done", {"tone": "success", "sub": "3 photos"}), ("Bedroom 2", "Done", {"tone": "success", "sub": "3 photos"}),
          ("Bathrooms", "Add photos", {"tone": "accent", "href": "MoveOut"}), ("Home gym", "Add photos", {"tone": "accent", "href": "MoveOut"})]),
    footer(button("Submit and check out", None, "disabled"), note="Your $500 deposit comes back after the host's 7 day review"),
])))
