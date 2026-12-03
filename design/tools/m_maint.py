from kit2 import *
from reg import add

NAV = ("athlete", "Trips")
NAVH = ("host", "Today")

add("MaintDashboard", "Maintenance dashboard", screen("Maintenance", [
    topbar("Maintenance", back="ActiveStay"),
    button("New request", "MaintCategory", "primary", "plus"),
    section("Open"),
    items([{"title": "Dishwasher leaking", "sub": "MR-311 · Routine · appointment Mar 3, 10 AM", "right": status("In progress"), "href": "MaintDetail", "lead": iconbox("water", "accent")}]),
    section("Recently closed", "History", "MaintHistory"),
    items([{"title": "Garage remote not working", "sub": "MR-298 · resolved Feb 20", "right": status("Resolved"), "href": "MaintHistory", "lead": iconbox("car")}]),
    banner("Something unsafe?", "Gas smell, fire, flooding or anyone hurt: call 911 first, then use Urgent issue.", "danger", "alert"),
    button("Urgent issue", "UrgentIssue", "secondary", "alert"),
], nav=NAV), "maint", "Athlete", "All maintenance requests for the current stay, open and closed.", "P0",
    data="Maintenance requests", states="Empty (no requests), loading", perm="Booking athlete")

CATS = [("water", "Plumbing"), ("bolt", "Electrical"), ("sun", "Heating or AC"), ("tool", "Appliance"), ("key", "Locks and doors"), ("wifi", "Internet"), ("home", "Structure"), ("dots", "Other")]
add("MaintCategory", "Create request: issue category", screen("New request", [
    topbar("What needs fixing?", back="MaintDashboard"), p("Step 1 of 4"), progress(25),
    grid([f'<a href="MaintDescribe.dc.html" style="display: flex; flex-direction: column; gap: 8px; padding: 14px; border-radius: 14px; border: 1px solid var(--pk-line); background: var(--pk-card); color: var(--pk-text); font-weight: 600; font-size: 14px">{icon(i, 22, "var(--pk-accent-text)")}{t}</a>' for i, t in CATS], 2, 8),
]), "maint", "Athlete", "Pick the kind of problem to route it correctly.", "P0",
    data="Category list", states="", perm="Booking athlete")

add("MaintDescribe", "Create request: describe issue", screen("Describe issue", [
    topbar("Describe it", back="MaintCategory"), p("Step 2 of 4 · Appliance"), progress(50),
    field("Short title", "Dishwasher leaking"),
    textarea("What's happening", "Water pools under the dishwasher after every cycle. Started yesterday.", h=110),
    select("Where", ["Kitchen", "Living room", "Primary bedroom", "Bathroom", "Garage", "Outside"]),
    footer(button("Next: photos", "MaintPhotos")),
]), "maint", "Athlete", "Title, description and location of the issue.", "P0",
    data="Request draft", states="Validation", perm="Booking athlete")

add("MaintPhotos", "Create request: attach photos", screen("Attach photos", [
    topbar("Add photos", back="MaintDescribe"), p("Step 3 of 4 · Photos help the host fix it faster"), progress(75),
    grid([art("kitchen", 110, 12, "Under sink"), art("kitchen", 110, 12, "Floor"), f'<button type="button" aria-label="Add photo" style="height: 110px; border-radius: 12px; border: 1px dashed var(--pk-accent); background: transparent; color: var(--pk-accent-text); display: flex; align-items: center; justify-content: center">{icon("camera", 24)}</button>'], 3, 8),
    p("Photos are shared with the host and ProKribs only.", 13),
    footer(button("Next: urgency", "MaintUrgency"), button("Skip", "MaintUrgency", "ghost")),
]), "maint", "Athlete", "Attach photos to a request.", "P1",
    data="Photo uploads", states="Uploading, failed", perm="Booking athlete")

UR, URC = segtabs("ur", ["Routine", "Soon", "Urgent safety"])
add("MaintUrgency", "Create request: urgency", screen("Urgency", [
    topbar("How urgent?", back="MaintPhotos"), p("Step 4 of 4"), progress(100), UR,
    panel("ur", 0, banner("Routine", "Fix within a normal schedule. You'll pick an appointment time.", "accent", "calendar")),
    panel("ur", 1, banner("Soon", "Affects daily life, like no hot water. The host is alerted right away.", "warning", "clock")),
    panel("ur", 2, banner("Urgent safety", "Gas, fire, flooding or no way to lock the home. Call 911 first if anyone is in danger.", "danger", "alert")),
    rows([("Okay to enter if I'm away", toggle(True)), ("Dog at home", toggle(True))]),
    p("Response times depend on the host and provider. ProKribs doesn't promise a time yet.", 12),
    footer(button("Submit request", "MaintSubmitted")),
], controls=[URC]), "maint", "Athlete", "Separate routine maintenance from urgent safety issues.", "P0",
    data="Urgency, entry permission", states="Validation", perm="Booking athlete")

add("MaintSubmitted", "Request submitted", screen("Request sent", [
    state_screen("check", "success", "Request MR-311 sent", "Dana was notified. You'll get updates here and by notification.",
                 rows([("Issue", "Dishwasher leaking"), ("Urgency", "Routine"), ("Next", "Host schedules a visit")])),
    footer(button("View request", "MaintDetail"), button("Back to stay", "ActiveStay", "secondary")),
]), "maint", "Athlete", "Confirms the request was sent and what happens next.", "P0",
    data="Request id", states="Success", perm="Booking athlete")

add("MaintDetail", "Maintenance request details", screen("Request MR-311", [
    topbar("Dishwasher leaking", back="MaintDashboard"), hstack([status("In progress"), status("Routine")]),
    grid([art("kitchen", 90, 12), art("kitchen", 90, 12)], 2, 8),
    rows([("Provider", "Valley Appliance Co. (sample)"), ("Appointment", "Mar 3, 10:00 AM", {"href": "MaintAppointment"}), ("Entry", "Okay if away · dog at home")]),
    items([{"title": "Status timeline", "sub": "4 updates", "href": "MaintTimeline", "lead": iconbox("history")},
           {"title": "Message about this request", "sub": "Dana R. and ProKribs", "href": "Inbox", "lead": iconbox("chat")}]),
], nav=NAV), "maint", "Athlete", "Everything about one request.", "P0",
    data="Request, provider, appointment", states="Loading, closed", perm="Booking athlete and host")

add("MaintTimeline", "Maintenance status timeline", screen("Timeline", [
    topbar("MR-311 timeline", back="MaintDetail"),
    timeline([("Submitted", "Feb 27, 8:12 PM · by Marcus J.", "done"), ("Host acknowledged", "Feb 27, 9:30 PM", "done"), ("Provider assigned", "Valley Appliance Co.", "done"),
              ("Visit scheduled", "Mar 3, 10:00 AM", "now"), ("Fixed", "Host marks resolved", "todo"), ("You confirm", "Or reopen if not fixed", "todo")]),
]), "maint", "Athlete", "Step-by-step history and what's next.", "P1",
    data="Request events", states="", perm="Booking athlete and host")

ap, apc = segtabs("slot", ["Mar 3, 10 AM", "Mar 3, 2 PM", "Mar 4, 9 AM"])
add("MaintAppointment", "Appointment scheduling", screen("Schedule visit", [
    topbar("Pick a time", back="MaintDetail"), p("Valley Appliance Co. offered these times."), ap,
    rows([("Visit length", "About 1 hour"), ("Entry", "Okay if you're away")]),
    footer(button("Confirm time", "MaintDetail"), button("None of these work", "Inbox", "ghost")),
], controls=[apc]), "maint", "Athlete", "Choose from offered appointment times.", "P1",
    data="Offered slots", states="No slots, confirmed", perm="Booking athlete")

add("HostMaintInbox", "Host maintenance inbox", screen("Maintenance", [
    topbar("Maintenance"),
    (lambda t: t[0])(segtabs("hm", ["Open", "Scheduled", "Done"])),
    panel("hm", 0, items([{"title": "Dishwasher leaking", "sub": "Summerlin 3BR · Marcus J. · 2 h ago", "right": status("Routine"), "href": "AssignProvider", "lead": iconbox("water", "accent")},
                          {"title": "Front door won't lock", "sub": "Henderson 2BR · Tyler W. · 10 min ago", "right": status("Urgent"), "href": "AssignProvider", "lead": iconbox("key", "danger")}])),
    panel("hm", 1, items([{"title": "AC check", "sub": "Lake view 4BR · Mar 5, 9 AM", "right": status("Assigned"), "href": "MarkResolved", "lead": iconbox("sun")}])),
    panel("hm", 2, items([{"title": "Garage remote", "sub": "Resolved Feb 20 · confirmed by tenant", "right": status("Resolved"), "lead": iconbox("car", "success")}])),
], nav=NAVH, controls=[segtabs("hm", ["Open", "Scheduled", "Done"])[1]]), "maint", "Host", "Host's queue of tenant requests by state, urgent first.", "P0",
    data="Requests across properties", states="Empty", perm="Property owner")

PR, PRC = segtabs("pv", ["My providers", "I'll fix it"])
add("AssignProvider", "Assign maintenance provider", screen("Assign provider", [
    topbar("Dishwasher leaking", back="HostMaintInbox"), PR,
    panel("pv", 0, items([{"title": "Valley Appliance Co.", "sub": "Appliances · used 3 times", "right": status("Proposed"), "lead": iconbox("tool")},
                          {"title": "Desert Plumbing (sample)", "sub": "Plumbing", "lead": iconbox("water")}])),
    panel("pv", 1, banner("You'll handle it", "Offer the tenant visit times yourself.", "accent", "calendar")),
    field("Offer visit times", "Mar 3 10 AM, Mar 3 2 PM, Mar 4 9 AM"),
    p("ProKribs doesn't supply providers yet. Hosts use their own.", 12),
    footer(button("Assign and send times", "HostMaintInbox")),
], controls=[PRC]), "maint", "Host", "Assign a provider and offer visit times.", "P1",
    data="Host providers, request", states="", perm="Property owner")

add("MarkResolved", "Mark issue resolved", screen("Mark resolved", [
    topbar("Mark resolved", back="HostMaintInbox"),
    textarea("What was done", "Replaced the door seal and drain hose.", h=90),
    grid([art("kitchen", 100, 12, "After"), f'<button type="button" aria-label="Add photo" style="height: 100px; border-radius: 12px; border: 1px dashed var(--pk-accent); background: transparent; color: var(--pk-accent-text); display: flex; align-items: center; justify-content: center">{icon("camera", 24)}</button>'], 2, 8),
    p("The tenant is asked to confirm. If they say it's not fixed, the request reopens.", 13),
    footer(button("Mark resolved", "HostMaintInbox")),
]), "maint", "Host", "Close a request with notes and after photos.", "P0",
    data="Resolution note, photos", states="", perm="Property owner")

add("ResolutionConfirm", "Athlete resolution confirmation", screen("Is it fixed?", [
    topbar(close="MaintDashboard"), hero("tool", "success"), h1("Dana says the dishwasher is fixed"),
    card('<div style="font-size: 14px; line-height: 1.5">"Replaced the door seal and drain hose."</div>', pad="16px"),
    art("kitchen", 120, 16, "After photo"),
    footer(button("Yes, it's fixed", "MaintHistory"), button("No, still broken", "ReopenIssue", "secondary")),
]), "maint", "Athlete", "Tenant confirms the fix or reopens.", "P0",
    data="Resolution", states="Confirmed, reopened", perm="Booking athlete")

add("ReopenIssue", "Reopen unresolved issue", screen("Reopen request", [
    topbar("Still not fixed", back="ResolutionConfirm"),
    textarea("What's still wrong", "Still leaking a little after a long cycle.", h=100),
    grid([art("kitchen", 100, 12, "Today"), f'<button type="button" aria-label="Add photo" style="height: 100px; border-radius: 12px; border: 1px dashed var(--pk-accent); background: transparent; color: var(--pk-accent-text); display: flex; align-items: center; justify-content: center">{icon("camera", 24)}</button>'], 2, 8),
    banner("ProKribs is copied", "Reopened requests are also visible to ProKribs support.", "accent", "users"),
    footer(button("Reopen request", "MaintDetail")),
]), "maint", "Athlete", "Send a request back when the fix didn't work.", "P1",
    data="Reopen note, photos", states="", perm="Booking athlete")

add("MaintHistory", "Maintenance history", screen("History", [
    topbar("Maintenance history", back="MaintDashboard"),
    items([{"title": "Dishwasher leaking", "sub": "MR-311 · fixed Mar 3 · confirmed", "right": status("Resolved"), "lead": iconbox("water", "success")},
           {"title": "Garage remote not working", "sub": "MR-298 · fixed Feb 20", "right": status("Resolved"), "lead": iconbox("car", "success")},
           {"title": "Wi-Fi drops at night", "sub": "MR-281 · reopened once · fixed Feb 9", "right": status("Resolved"), "lead": iconbox("wifi", "success")}]),
], nav=NAV), "maint", "Athlete", "Closed requests for the stay.", "P2",
    data="Closed requests", states="Empty", perm="Booking athlete and host")
