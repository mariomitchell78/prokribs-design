"""Prototype wiring for buttons that the screen templates leave without a handler.

The build writes the rules for each screen into the page as window.PK_WIRE, and
runtime.js applies them. A rule matches a button whose text starts with the key.

  go     open another screen
  toast  show a short message for an action the prototype only simulates
  multi  the button is one of several chips that toggle independently

Buttons without a rule that sit in a row of sibling buttons act as a single
choice, and "-" / "+" beside a number act as a stepper. check_v2.js fails any
screen that still has a button with no behavior.

Every toast below marks a future backend or device dependency. They are listed
in FRONTEND_HANDOFF.md under "Simulated actions".
"""

MONTH = "The prototype shows one sample month. The app pages through months here."
PHOTO = "Photo added. Uploads are simulated in the prototype."
FILE = "File attached. Uploads are simulated in the prototype."
PDF = "PDF download is simulated in the prototype."

# Rules that apply on every screen.
GLOBAL = {
    "Previous month": {"toast": MONTH},
    "Next month": {"toast": MONTH},
    "Add photos": {"toast": PHOTO},
    "Add photo": {"toast": PHOTO},
    "Download PDF": {"toast": PDF},
}

AMENITIES = ["Home gym", "Gated", "Pets OK", "Pool", "Garage", "Blackout rooms"]

SCREENS = {
    "SignUp": {"Team staff": {"go": "TeamInvite"}},
    "AthleteProfile": {"Prove your status": {"toast": FILE}},
    "MoreInfoNeeded": {"Upload a new document": {"toast": FILE}, "Send for review": {"go": "UnderReview"}},
    "UnderReview": {"Turn on": {"go": "PushPermission"}},
    "Filters": {a: {"multi": True} for a in AMENITIES},
    "Listing": {"Save": {"toast": "Saved to your homes."}},
    "PhotosLocked": {"Save this home": {"toast": "Saved to your homes."}},
    "Search": {"Sort: commute": {"toast": "Sorted by commute time to the practice facility."}},
    "ShareListing": {"Copy link": {"toast": "Private link copied. It expires in 7 days."}},
    "RecentlyViewed": {"Clear history": {"toast": "Recently viewed homes cleared."}},
    "AddCard": {"Pay with Apple Pay": {"toast": "Apple Pay is simulated. The app uses Stripe's wallet sheet here."}},
    "LeasePending": {"Send a reminder": {"toast": "Reminder sent to the host."}},
    "DocumentDetail": {"Download": {"toast": PDF}, "Share": {"toast": "The app opens the phone's share sheet here."}},
    "DocumentUpload": {"Take a photo or choose a file": {"toast": FILE}},
    "CheckInDetails": {"Get directions": {"toast": "The app opens the phone's maps app here."}},
    "UrgentIssue": {"Call ProKribs now": {"toast": "Calling is simulated. Support hours and phone line are a pending decision (D9)."}},
    "EarlyExit": {"Add proof": {"toast": FILE}},
    "TeamPendingInvite": {"Resend invite": {"toast": "Invite sent again."}},
    "TeamTradeReloc": {"Invite Phoenix coordinator": {"toast": "Invite sent to the Phoenix housing coordinator."}},
    "TeamReportExport": {"Export": {"toast": "Report export is simulated. The app emails a CSV or PDF here."}},
    "AdminAudit": {"Export log": {"toast": "Audit log export is simulated in the prototype."}},
    "Contact": {"Send message": {"go": "SupportTicket"}},
    "Inbox": {"Send": {"toast": "Message sent."}},
    "AttachmentPreview": {"Save": {"toast": "Saved to your documents."}},
    "Devices": {"Sign out all other devices": {"toast": "Signed out of all other devices."}},
    "AccountRecovery": {"Use a backup code": {"go": "TwoStep"}, "Verify with ID and selfie": {"go": "RecoveryVerify"}},
    "DataRequest": {"See my data": {"go": "DownloadData"}, "Correct my data": {"go": "SupportNew"}, "Delete my data": {"go": "DeleteAccount"}},
}


def rules_for(name):
    r = dict(GLOBAL)
    r.update(SCREENS.get(name, {}))
    return r


def simulated_actions():
    """(screen, button, message) for every toast, for the handoff doc."""
    out = [("All screens", k, v["toast"]) for k, v in GLOBAL.items() if "toast" in v]
    for screen, rules in sorted(SCREENS.items()):
        out += [(screen, k, v["toast"]) for k, v in rules.items() if "toast" in v]
    return out
