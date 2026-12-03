from kit2 import *
from reg import add

NOTE = "Concept only. No insurer, coverage limits or terms are chosen. Nothing here is an offer of insurance."
P = [("ProtectRenters", "Renters insurance", "umbrella", "Athlete", "Covers your belongings and liability while you stay.", ["Proof could upload automatically", "Could be bought during booking", "Policy shown in the document center"]),
     ("ProtectDamage", "Damage protection", "tool", "Athlete", "Could cover accidental damage instead of using your deposit.", ["Fewer deposit disputes", "Claim handled by a third party", "Cost per stay to be set"]),
     ("ProtectDeposit", "Deposit alternative", "card", "Athlete", "Pay a small fee instead of holding a deposit.", ["Less cash tied up at move-in", "Fee is not refundable", "Host still protected for damage"]),
     ("ProtectCancel", "Trade and release protection", "plane", "Athlete", "Could cover remaining rent if you're traded or released mid-stay.", ["Tied to the early exit policy", "Needs proof of the roster move", "Depends on a provider being chosen"]),
     ("ProtectHost", "Host protection", "home", "Host", "Could cover damage beyond the deposit for hosts.", ["Supports host confidence in new listings", "Claims start from move-out photos", "Coverage amount to be set"]),
     ("ProtectLiability", "Host liability", "shield", "Host", "Could cover injuries at the property.", ["Usually required by many landlords", "Would sit alongside the host's own policy", "Needs legal review per state"])]

add("ProtectionOverview", "Protection overview", screen("Protection", [
    topbar("Protection", back="Profile"), future_ribbon(), p(NOTE, 13),
    items([{"title": t, "sub": f"{r} · {d}", "href": n, "lead": iconbox(ic)} for n, t, ic, r, d, _ in P]),
    button("Compare options", "ProtectCompare", "secondary", "compare"),
]), "protect", "Athlete, Host", "Hub for proposed protection products.", "P3", scope="Future", data="", states="", perm="Signed in")

for n, t, ic, r, d, bl in P:
    add(n, t, screen(t, [
        topbar(t, back="ProtectionOverview"), future_ribbon(), hero(ic, "accent"), h1(t), p(d),
        bullets(bl, "muted"),
        rows([("Provider", pending("Not chosen")), ("Coverage", pending()), ("Price", pending())]),
        p(NOTE, 12),
        footer(button("Notify me", "ProtectionOverview", "secondary", "bell")),
    ]), "protect", r, f"Proposed: {d[0].lower() + d[1:]}", "P3", scope="Future", data="", states="", perm="Signed in")

add("ProtectCompare", "Protection comparison", screen("Compare protection", [
    topbar("Compare", back="ProtectionOverview"), future_ribbon(),
    card("".join(f'<div style="display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: 8px; padding: 9px 0; font-size: 13px; {"border-bottom: 1px solid var(--pk-divider)" if i < 3 else ""}"><span style="color: var(--pk-muted)">{k}</span><span>{a}</span><span>{b}</span></div>'
                 for i, (k, a, b) in enumerate([("", "Deposit", "Deposit alternative"), ("Paid at move-in", "$500, refundable", "Fee, not refundable"), ("Damage", "Taken from deposit", "Handled by provider"), ("Status", "Live today", "Proposed")])), pad="4px 14px"),
    p(NOTE, 12),
]), "protect", "Athlete", "How a deposit compares with a proposed alternative.", "P3", scope="Future", data="", states="", perm="Signed in")

add("ProtectClaim", "Protection claim", screen("Start a claim", [
    topbar("Start a claim", back="ProtectionOverview"), future_ribbon(),
    p("How a claim could start once a provider exists. Today, damage goes through the deposit claim flow."),
    timeline([("Report the damage", "Photos and description", "now"), ("Provider review", "Timing set by provider", "todo"), ("Decision", "Shared with both sides", "todo")]),
    footer(button("Use today's damage claim", "DamageClaim")),
]), "protect", "Athlete, Host", "Future claim flow, pointing to the live deposit claim.", "P3", scope="Future", data="", states="", perm="Signed in")
