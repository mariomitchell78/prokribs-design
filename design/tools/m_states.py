from kit2 import *
from reg import add

B = BOOKINGS["PK-1042"]


def sk_card():
    return card(f'<div style="display: flex; gap: 12px; align-items: center"><div style="width: 64px; height: 64px; border-radius: 12px; background: var(--pk-fill)"></div><div style="flex: 1; display: flex; flex-direction: column; gap: 8px">{skeleton(3, 10)}</div></div>', pad="12px")


add("LoadingState", "Loading state", screen("Loading", [
    topbar("Search"), '<div aria-busy="true" aria-label="Loading homes" style="display: flex; flex-direction: column; gap: 12px">',
    '<div style="height: 44px; border-radius: 12px; background: var(--pk-fill)"></div>', sk_card(), sk_card(), sk_card(), '</div>',
    p("Shapes match the content that's coming so nothing jumps when it loads.", 12),
], nav=("athlete", "Search")), "states", "All roles", "Pattern for any list while data loads.", "P0",
    data="", states="Loading", perm="Any")

add("EmptyState", "Empty state", screen("Saved", [
    topbar("Saved"),
    state_screen("heart", "muted", "No saved homes yet", "Tap the heart on any home to keep it here and compare later."),
    footer(button("Browse homes", "Search")),
], nav=("athlete", "Home")), "states", "All roles", "Pattern for an empty list with one clear next step.", "P0",
    data="", states="Empty", perm="Any")

add("ProcessingState", "Pending / processing state", screen("Processing", [
    state_screen("clock", "accent", "Processing your payment", f"{money(B.due_today)} to Visa 4242. This usually takes a few seconds. Don't close the app.",
                 '<div style="height: 6px; border-radius: 3px; background: var(--pk-fill); overflow: hidden"><div style="width: 60%; height: 6px; background: var(--pk-accent)"></div></div>'),
]), "states", "All roles", "In-flight state for actions that wait on a server.", "P0",
    data="", states="Pending", perm="Any")

add("RejectedState", "Rejected state", screen("Not approved", [
    topbar(close="TeamDashboard"),
    state_screen("close", "danger", "Booking not approved", "Jordan Lee declined Desert modern 2BR for Kai R. Reason: over the per-athlete budget.",
                 rows([("Request", "PK-1071"), ("Declined", "Feb 12, 2027")])),
    footer(button("Find another home", "TeamSearch"), button("Message Jordan", "Conversations", "secondary")),
]), "states", "All roles", "Pattern for a declined request with the reason and a way forward.", "P1",
    data="", states="Rejected", perm="Any")

add("ExpiredState", "Expired state", screen("Link expired", [
    topbar(close="Main"),
    state_screen("clock", "muted", "This invite has expired", "Team invites last 7 days. Ask Jordan Lee for a new one.",
                 rows([("Sent", "Jan 2, 2027"), ("Expired", "Jan 9, 2027")])),
    footer(button("Request a new invite", "SupportNew"), button("Sign in instead", "SignIn", "secondary")),
]), "states", "All roles", "Pattern for expired invites, links and offers.", "P1",
    data="", states="Expired", perm="Any")

cf, cfc = sheet("cf", "Turn off autopay?", p(f"You'll need to pay {money(B.recurring[0].charge)} by hand before Mar 1. Late payments can affect your stay.", 14), "Turn off", "Autopay", True, "Keep autopay")
add("ConfirmState", "Confirmation dialog", screen("Autopay", [
    topbar("Autopay", back="FinOverview"),
    rows([("Autopay", toggle(True)), ("Card", "Visa 4242"), ("Next charge", f"{money(B.recurring[0].charge)} · Mar 1")]),
    p("Tap to see the confirmation pattern."), open_btn("cf", "Turn off autopay", "secondary"),
], overlay=cf, controls=[cfc]), "states", "All roles", "Pattern for confirming risky or hard to undo actions.", "P0",
    data="", states="Confirmation", perm="Any")

RT, RTC = segtabs("rt", ["Failed", "Retrying"])
add("RetryState", "Retry state", screen("Couldn't load", [
    topbar("Payments", back="FinOverview"), RT,
    panel("rt", 0, card(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center; padding: 16px 0">{hero("refresh", "warning", 56)}<span style="font-weight: 600">Couldn\'t load your payments</span><span style="font-size: 13px; color: var(--pk-muted)">Check your connection and try again. Nothing was charged.</span></div>', pad="14px")),
    panel("rt", 1, card(f'<div aria-busy="true" style="display: flex; flex-direction: column; gap: 10px">{skeleton(3, 12)}<span style="font-size: 13px; color: var(--pk-muted)">Trying again…</span></div>', pad="16px")),
    footer(open_btn("rt", "Try again")),
], controls=[RTC]), "states", "All roles", "Pattern for a failed load with a retry.", "P0",
    data="", states="Error, retrying", perm="Any")

add("MaintenanceMode", "Maintenance mode", screen("Maintenance", [
    state_screen("wrench", "accent", "ProKribs is getting an update", "Bookings and payments are paused for a short time. Your current stay, door codes and urgent help still work.",
                 rows([("Started", "2:00 AM PT"), ("Back by", "About 3:00 AM PT")])),
    footer(button("Urgent home issue", "UrgentIssue", "secondary")),
]), "states", "All roles", "What members see during planned downtime.", "P1",
    data="", states="Maintenance", perm="Any")

ST = [("Loading", "LoadingState"), ("Empty", "EmptyState"), ("No results", "NoResults"), ("Processing", "ProcessingState"), ("Success", "PaymentConfirmation"),
      ("Rejected", "RejectedState"), ("Expired", "ExpiredState"), ("Restricted", "AccountRestricted"), ("No access", "NoAccess"), ("Confirmation", "ConfirmState"),
      ("Retry", "RetryState"), ("Error", "ErrorScreen"), ("Offline", "Offline"), ("Session expired", "SessionExpired"), ("Maintenance", "MaintenanceMode")]
add("StatesGallery", "App states gallery", screen("App states", [
    topbar("App states"), p("Every reusable state pattern in one place."),
    grid([f'<a href="{n}.dc.html" style="display: flex; align-items: center; justify-content: space-between; padding: 12px; border-radius: 12px; background: var(--pk-card); border: 1px solid var(--pk-line); color: var(--pk-text); font-size: 13px; font-weight: 600">{t}{icon("chev", 14, "var(--pk-muted)")}</a>' for t, n in ST], 2, 8),
]), "states", "Product team", "Index of all state patterns for the team and developers.", "P1",
    data="", states="", perm="Internal")
