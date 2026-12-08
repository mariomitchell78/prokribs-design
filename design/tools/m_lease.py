from kit2 import *
from reg import add

B = BOOKINGS["PK-1042"]
NAV = ("athlete", "Trips")


def docrow(title, sub, st, href, ic="doc"):
    return {"title": title, "sub": sub, "right": status(st), "href": href, "lead": iconbox(ic, "accent" if st in ("Pending signature", "Draft") else None)}


add("LeaseOverview", "Lease agreement overview", screen("Stay agreement", [
    topbar("Stay agreement", back="ActiveStay"), demo_note(),
    card(f'<div style="display: flex; flex-direction: column; gap: 10px"><div style="display: flex; justify-content: space-between; align-items: center"><span style="font-weight: 600">Agreement LA-1042</span>{status("Pending signature")}</div>'
         f'{kv("Home", B.home)}{kv("Term", B.dates)}{kv("Monthly rent", money(B.monthly))}{kv("Deposit", money(DEPOSIT))}{kv("Version", "Template v0.3 (draft)")}</div>', pad="16px"),
    timeline([("Created from booking", "Jan 21", "done"), ("Host signed", "Dana R. · Jan 21", "done"), ("You sign", "Needed before move-in", "now"), ("Fully signed copy", "Sent to both sides", "todo")]),
    footer(button("Review and sign", "LeaseReview"), button("All documents", "DocumentCenter", "secondary")),
]), "lease", "Athlete", "Status of the stay agreement and who still needs to sign.", "P0",
    data="Agreement metadata, signers, status", states="Draft, pending, signed, expired, rejected", perm="Parties to the booking")

add("LeaseReview", "Lease review", screen("Review agreement", [
    topbar("Review agreement", back="LeaseOverview"), demo_note("Sample clauses pending legal approval. Not a final lease."),
    card("".join(f'<div style="display: flex; flex-direction: column; gap: 4px; padding: 10px 0; {"border-bottom: 1px solid var(--pk-divider)" if i < 4 else ""}"><span style="font-weight: 600; font-size: 14px">{t}</span><span style="font-size: 13px; line-height: 1.5; color: var(--pk-muted)">{d}</span></div>'
                 for i, (t, d) in enumerate([("1. Term", B.dates + ", 120 nights."), ("2. Payments", f"{money(B.due_today)} at acceptance, then {len(B.recurring)} payments of {money(B.recurring[0].charge)}."),
                                             ("3. Deposit", f"{money(DEPOSIT)}, returned after move-out unless a claim is approved."), ("4. House rules", "Up to 4 guests, 1 dog, no parties. Two strike policy applies."),
                                             ("5. Early exit", "Trade or release terms: decision pending.")])), pad="4px 16px"),
    '<label style="display: flex; align-items: flex-start; gap: 10px; font-size: 14px; line-height: 1.45"><input type="checkbox" style="width: 22px; height: 22px; margin: 0; accent-color: #268EF1; flex-shrink: 0">I have read the full agreement</label>',
    footer(button("Continue to sign", "LeaseSign")),
]), "lease", "Athlete", "Readable summary of agreement sections before signing.", "P0",
    data="Agreement sections", states="Loading document, error", perm="Parties to the booking")

add("LeaseSign", "Electronic signature (simulated)", screen("Sign agreement", [
    topbar("Sign agreement", back="LeaseReview"), p("Sign with your finger. This is a simulated signature for the prototype."),
    field("Full legal name", "Marcus Johnson"),
    signature_pad("sg"),
    p("By signing you agree to the stay agreement LA-1042. We record the date, time and device.", 12),
    footer(button("Sign and finish", "LeaseSigned")),
], controls=[("seg", "sg", 2, 0)]), "lease", "Athlete", "Simulated electronic signature.", "P0",
    data="Signer identity, signature capture", states="Unsigned, signed", perm="Named signer only")

add("LeaseSigned", "Signature confirmation", screen("Agreement signed", [
    state_screen("pen", "success", "Agreement signed", "LA-1042 is fully signed. A copy is in your document center.",
                 rows([("Signed", "Jan 22, 2027 · 7:41 PM"), ("Device", "iPhone 16 Pro"), ("Copy sent to", "m•••••@email.com")])),
    footer(button("View signed copy", "DocumentDetail"), button("Back to trip", "Trip", "secondary")),
]), "lease", "Athlete", "Confirmation that the agreement is fully signed.", "P0",
    data="Signature record", states="Success", perm="Signer")

add("LeasePending", "Pending signature", screen("Waiting on signature", [
    topbar("Agreement LA-1057", back="DocumentCenter"),
    card(f'<div style="display: flex; justify-content: space-between; align-items: center"><span style="font-weight: 600">Henderson 2BR · Tyler W.</span>{status("Pending signature")}</div>', pad="14px"),
    timeline([("You signed", "Mar 2", "done"), ("Waiting on host", "Dana R. was reminded today", "now"), ("Fully signed", "Needed before Mar 10 move-in", "todo")]),
    banner("Move-in depends on this", "Door codes unlock only after both sides sign.", "warning", "alert"),
    footer(button("Send a reminder", None, "secondary", "bell")),
]), "lease", "Athlete", "Agreement waiting on the other party.", "P1",
    data="Agreement signers and status", states="Pending, expired", perm="Parties")

add("SignedAgreements", "Signed agreements", screen("Signed agreements", [
    topbar("Signed agreements", back="DocumentCenter"),
    items([docrow("Stay agreement LA-1042", "Summerlin 3BR · signed Jan 22", "Signed", "DocumentDetail"),
           docrow("Stay agreement LA-0871", "Downtown loft · signed Aug 20, 2026", "Signed", "DocumentDetail"),
           docrow("Terms of Service v1.0", "Accepted Oct 21, 2026", "Signed", "LegalDoc"),
           docrow("Amendment AM-1042-1", "Pet added · signed Feb 5", "Signed", "LeaseAmendment")]),
], nav=NAV), "lease", "Athlete", "Archive of everything the athlete has signed.", "P1",
    data="Signed documents", states="Empty", perm="Own documents")

add("LeaseAmendment", "Lease amendment", screen("Amendment", [
    topbar("Amendment AM-1042-2", back="LeaseOverview"), demo_note(),
    status("Pending signature"),
    card(f'<div style="display: flex; flex-direction: column; gap: 10px"><span style="font-weight: 600">What changes</span>'
         f'{kv("Move-out date", "May 31 → Jun 14")}{kv("Added nights", "14")}{kv("Added payment", "Final partial payment")}{kv("Requested by", "Marcus J.")}</div>', pad="16px"),
    p("Everything else in LA-1042 stays the same.", 13),
    footer(button("Review and sign", "LeaseSign"), button("Decline", "ExtensionRejected", "secondary")),
]), "lease", "Athlete", "A change to a signed agreement, shown as a clear before and after.", "P1",
    data="Amendment diff", states="Draft, pending, signed, rejected", perm="Parties")

add("ExtensionApproved", "Extension approval", screen("Extension approved", [
    state_screen("check", "success", "Dana approved your extension", "Your stay now ends Jun 14. Sign the amendment to make it official.",
                 rows([("New move-out", "Jun 14"), ("Amendment", "AM-1042-2", {"href": "LeaseAmendment"})])),
    footer(button("Sign amendment", "LeaseAmendment")),
]), "lease", "Athlete", "Host approved an extension; next step is signing.", "P1",
    data="Extension decision", states="Approved", perm="Booking athlete")

add("ExtensionRejected", "Extension rejection", screen("Extension declined", [
    state_screen("close", "muted", "Extension not available", "Dana can't extend past May 31. The home is booked from Jun 1.",
                 items([{"title": "Lake view 4BR", "sub": "Free Jun 1 to Jul 15 · 16 min to facility", "href": "Listing", "lead": thumb("pool")}])),
    footer(button("See homes for June", "Search"), button("Back to stay", "ActiveStay", "secondary")),
]), "lease", "Athlete", "Host declined; offers alternatives.", "P1",
    data="Decision, alternatives", states="Rejected", perm="Booking athlete")

DC, DCC = segtabs("dc", ["All", "Pending", "Signed", "Expired"])
add("DocumentCenter", "Document center", screen("Documents", [
    topbar("Documents", back="Profile"), DC,
    panel("dc", 0, items([docrow("Stay agreement LA-1042", "Needs your signature", "Pending signature", "LeaseOverview"),
                          docrow("Renters insurance", "Expires Mar 1", "Expired", "DocExpiring", "shield"),
                          docrow("Playing status proof", "Contract page · reviewed", "Signed", "DocumentDetail", "trophy"),
                          docrow("Amendment AM-1042-2", "Draft from extension", "Draft", "LeaseAmendment")])),
    panel("dc", 1, items([docrow("Stay agreement LA-1042", "Needs your signature", "Pending signature", "LeaseOverview")])),
    panel("dc", 2, items([docrow("Stay agreement LA-0871", "Signed Aug 20, 2026", "Signed", "SignedAgreements")])),
    panel("dc", 3, items([docrow("Renters insurance", "Expired Mar 1", "Expired", "DocExpiring", "shield")])),
    button("Upload a document", "DocumentUpload", "secondary", "upload"),
], nav=("athlete", "Profile"), controls=[DCC]), "lease", "Athlete", "Every agreement and uploaded document with draft, pending, signed, expired and rejected states.", "P0",
    data="Documents with status", states="Empty per tab", perm="Own documents")

add("DocumentDetail", "Document details", screen("Document", [
    topbar("LA-1042", back="DocumentCenter"),
    card(f'<div style="height: 220px; border-radius: 10px; background: #FFFFFF; padding: 16px; display: flex; flex-direction: column; gap: 8px">'
         + "".join(f'<div style="height: 8px; width: {w}%; border-radius: 4px; background: #D5D9DF"></div>' for w in (60, 90, 85, 92, 70, 88, 40, 90, 76))
         + '<div style="margin-top: auto; font: italic 20px Georgia, serif; color: #0A0B0D">M. Johnson</div></div>', pad="12px"),
    rows([("Status", status("Signed")), ("Signed", "Jan 22, 2027"), ("Kept until", pending("Retention pending"))]),
    hstack([button("Download", None, "secondary", "download"), button("Share", None, "secondary", "share")]),
]), "lease", "Athlete", "Preview a document with status and retention.", "P1",
    data="Document file and metadata", states="Loading preview, unavailable", perm="Owner or signer")

UP, UPC = segtabs("dt", ["Insurance", "ID", "Other"])
add("DocumentUpload", "Document upload", screen("Upload document", [
    topbar("Upload", back="DocumentCenter"), p("What are you uploading?"), UP,
    f'<button type="button" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; height: 170px; border-radius: 16px; border: 1px dashed var(--pk-accent); background: var(--pk-card); color: var(--pk-text); font: 500 14px Inter, sans-serif">{icon("upload", 28, "var(--pk-accent-text)")}Take a photo or choose a file<span style="font-size: 12px; color: var(--pk-muted)">PDF, JPG or PNG up to 10 MB</span></button>',
    field("Expires on (if any)", "", placeholder="MM / DD / YYYY"),
    banner("Who can see it", "Only you and the ProKribs review team. Hosts never see your documents.", "accent", "lock"),
    footer(button("Upload", "DocumentCenter")),
], controls=[UPC]), "lease", "Athlete", "Add insurance, ID or other documents with an expiry date.", "P1",
    data="File, type, expiry", states="Uploading, failed, too large", perm="Own account")

add("DocExpiring", "Expiring document notice", screen("Document expiring", [
    topbar(close="DocumentCenter"), hero("shield", "warning"), h1("Your renters insurance expires Mar 1"),
    p("Your stay agreement requires active renters insurance. Upload a renewed policy to stay in good standing."),
    rows([("Policy", "Renters insurance"), ("Expires", "Mar 1, 2027", {"tone": "warning"}), ("Needed for", B.id)]),
    footer(button("Upload new policy", "DocumentUpload"), button("Remind me tomorrow", "DocumentCenter", "secondary")),
]), "lease", "Athlete", "Prompt to replace a document before it lapses.", "P1",
    data="Document expiry", states="Expiring, expired", perm="Owner")
