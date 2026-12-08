from kit2 import *
from reg import add

NAVP = ("athlete", "Profile")

add("ReportUser", "Report user", screen("Report", [
    topbar("Report someone", back="Conversations"),
    choices(["Asked to pay outside ProKribs", "Harassment or threats", "Shared my private info", "Fake identity", "Something else"], 0),
    textarea("What happened", "", "Add dates or messages if you can", 80),
    rows([("Also block this person", toggle(True))]),
    p("Reports are private. If anyone is in danger, call 911 first.", 12),
    footer(button("Send report", "ReportSent")),
]), "trust", "All roles", "Report a member for unsafe or off-platform behavior.", "P0",
    data="Report reason, details", states="", perm="Signed in")

add("ReportSent", "Report received", screen("Report sent", [
    state_screen("shield", "accent", "Thanks for telling us", "Our trust team reviews every report. We'll message you if we need more.",
                 rows([("Reference", "TR-3307"), ("Blocked", "Yes")])),
    footer(button("Back to inbox", "Conversations")),
]), "trust", "All roles", "Confirmation after a report.", "P1", data="", states="", perm="Reporter")

add("BlockUser", "Block user", screen("Block", [
    topbar(close="Conversations"), hero("ban", "danger"), h1("Block Chris P.?"),
    bullets(["They can't message you or see your profile", "Existing bookings stay in place", "They aren't told you blocked them"], "muted"),
    footer(button("Block", "Conversations", "danger"), button("Cancel", "Conversations", "secondary")),
]), "trust", "All roles", "Stop someone from contacting you.", "P1", data="", states="", perm="Signed in")

add("VerificationRejected", "Verification rejected", screen("Not verified", [
    topbar(close="Profile"), hero("close", "danger"), h1("We couldn't verify your account"),
    p("The name on your ID doesn't match the name on your playing status proof."),
    rows([("Reviewed", "Oct 22, 2026"), ("Reference", "VR-1180")]),
    footer(button("Upload new documents", "VerifyID"), button("Appeal this decision", "VerificationAppeal", "secondary")),
]), "trust", "Athlete, Host", "Explains why verification failed and what to do next.", "P0",
    data="Decision, reason", states="", perm="Applicant")

add("VerificationAppeal", "Verification appeal", screen("Appeal", [
    topbar("Appeal VR-1180", back="VerificationRejected"),
    p("Tell us why the decision should change. A different reviewer will look at it."),
    textarea("Your reason", "My contract uses my legal name, my ID uses my middle name.", h=90),
    photos(0, add=1, h=72),
    rows([("Review time", pending())]),
    footer(button("Send appeal", "AppealSent")),
]), "trust", "Athlete, Host", "Ask for a second review with supporting files.", "P1",
    data="Appeal text, files", states="", perm="Applicant")

add("AppealSent", "Appeal submitted", screen("Appeal sent", [
    state_screen("clock", "warning", "Appeal sent", "A different reviewer will decide. You'll get a notification either way.",
                 rows([("Reference", "AP-051"), ("Status", status("Under review"))])),
    footer(button("Done", "Profile")),
]), "trust", "Athlete, Host", "Confirmation of a submitted appeal.", "P1", data="", states="", perm="Applicant")

add("AccountSuspended", "Account suspended", screen("Suspended", [
    hero("ban", "danger"), h1("Your account is suspended"),
    p("After a second confirmed house rules violation, booking and messaging are paused while we review."),
    rows([("Since", "Jan 4, 2027"), ("Reason", "Second strike"), ("Your stay", "Ends Jan 18 per the agreement")]),
    footer(button("Appeal", "SuspensionAppeal"), button("Contact support", "SupportNew", "secondary")),
]), "trust", "All roles", "What a suspended member sees when they open the app.", "P0",
    data="Suspension record", states="", perm="Suspended member")

add("SuspensionAppeal", "Suspension appeal", screen("Appeal suspension", [
    topbar("Appeal", back="AccountSuspended"),
    textarea("What should we know", "There were 4 overnight guests, which is the limit.", h=90),
    photos(0, add=1, h=72),
    footer(button("Send appeal", "AppealSent")),
]), "trust", "All roles", "Appeal a suspension.", "P1", data="Appeal", states="", perm="Suspended member")

add("AccountRestricted", "Restricted account", screen("Restricted", [
    hero("lock", "warning"), h1("Some features are paused"),
    p("Your renters insurance expired, so new booking requests are paused. Everything else works."),
    rows([("Can't do", "Request new homes"), ("Still works", "Messages, payments, current stay"), ("To fix", "Upload a current policy")]),
    footer(button("Upload policy", "DocumentUpload")),
]), "trust", "All roles", "Partial restriction with the exact fix.", "P1", data="Restriction reason", states="", perm="Member")

add("AccountRecovery", "Account recovery", screen("Recover account", [
    topbar("Recover account", back="SignIn"),
    p("Lost your phone or can't get codes? We'll confirm it's you with a new ID check."),
    field("Email on the account", "m•••••@email.com"),
    choices([("Use a backup code", "From when you set up two-step"), ("Verify with ID and selfie", "Takes a few minutes")], 1),
    footer(button("Continue", "RecoveryVerify")),
]), "trust", "All roles", "Get back in without the usual second factor.", "P0", data="", states="Rate limited", perm="Public")

add("RecoveryVerify", "Recovery identity check", screen("Confirm it's you", [
    topbar("Confirm it's you", back="AccountRecovery"), hero("faceid", "accent"),
    h1("Take a quick selfie"), p("We compare it to the ID on file. Your selfie is deleted after the check."),
    rows([("Then", "All other devices are signed out"), ("And", "You set a new password and two-step")]),
    footer(button("Start check", "SecureAccount")),
]), "trust", "All roles", "Identity check during recovery.", "P0", data="Selfie (simulated)", states="Failed match", perm="Public")

add("PrivacyPrefs", "Privacy preferences", screen("Privacy", [
    topbar("Privacy", back="Profile"),
    rows([("Show my team to hosts", toggle(False)), ("Show my photo to hosts", "After acceptance"), ("Let teams find me", toggle(True)), ("Personalized recommendations", toggle(True))]),
    items([{"title": "Your documents", "sub": "ID, status proof, insurance", "href": "IDDocuments", "lead": iconbox("doc")},
           {"title": "Download your data", "href": "DownloadData", "lead": iconbox("download")},
           {"title": "How long we keep data", "href": "DataRetention", "lead": iconbox("clock")},
           {"title": "Privacy request", "sub": "Access, correct or delete", "href": "DataRequest", "lead": iconbox("shield")}]),
], nav=NAVP), "trust", "All roles", "Control what others see and manage personal data.", "P0", data="Privacy settings", states="", perm="Own account")

add("IDDocuments", "Identity document management", screen("Your documents", [
    topbar("Identity documents", back="PrivacyPrefs"),
    items([{"title": "Driver's license", "sub": "Verified Oct 22, 2026 · image deleted", "right": status("Verified"), "lead": iconbox("user")},
           {"title": "Playing status proof", "sub": "Contract page · kept until review ends", "right": status("Verified"), "lead": iconbox("trophy")},
           {"title": "Renters insurance", "sub": "Expires Mar 1", "right": status("Expired"), "href": "DocExpiring", "lead": iconbox("shield")}]),
    banner("Only reviewers see these", "Hosts and team staff never see your ID images.", "accent", "lock"),
]), "trust", "All roles", "What identity documents ProKribs holds and their status.", "P1", data="Document list", states="", perm="Owner")

add("DataRetention", "Data retention information", screen("Data retention", [
    topbar("How long we keep data", back="PrivacyPrefs"), demo_note("Retention periods need legal review."),
    rows([("ID images", pending("Retention pending")), ("Selfies", "Deleted after the check"), ("Signed agreements", pending("Retention pending")),
          ("Messages", pending("Retention pending")), ("Payment records", pending("Retention pending"))]),
]), "trust", "All roles", "Retention for each data type, set by legal.", "P1", data="", states="", perm="Public")

add("DataRequest", "Data request", screen("Privacy request", [
    topbar("Privacy request", back="PrivacyPrefs"),
    choices([("See my data", "Get a copy"), ("Correct my data", ""), ("Delete my data", "Closes your account")], 0),
    textarea("Details", "", "Optional", 60),
    footer(button("Send request", "DownloadData")),
]), "trust", "All roles", "Start an access, correction or deletion request.", "P1", data="", states="", perm="Own account")

add("DownloadData", "Download your data", screen("Your data", [
    topbar("Download your data", back="PrivacyPrefs"),
    timeline([("Request received", "Jan 22", "done"), ("Preparing file", "Bookings, messages, payments", "now"), ("Ready to download", "Link sent to your email", "todo")]),
    p("The download link works for 7 days and needs you to sign in.", 12),
]), "trust", "All roles", "Status of a data export.", "P2", data="Export job", states="Ready, expired", perm="Own account")

add("DeletionConfirmed", "Deletion confirmation", screen("Account deleted", [
    state_screen("trash", "muted", "Your account is scheduled for deletion", "You can sign back in to cancel before Feb 21, 2027.",
                 rows([("Kept for legal reasons", "Payment records, signed agreements"), ("Retention", pending())])),
    footer(button("Done", "Main")),
]), "trust", "All roles", "After confirming delete account.", "P1", data="", states="", perm="Own account")

add("SecurityActivity", "Security activity history", screen("Security activity", [
    topbar("Security activity", back="Security"),
    items([{"title": "Signed in", "sub": "iPhone 16 Pro · Las Vegas · now", "lead": iconbox("phone")},
           {"title": "New device", "sub": "iPad · Las Vegas · Jan 20", "lead": iconbox("laptop", "warning")},
           {"title": "Password changed", "sub": "Jan 3", "lead": iconbox("lock")},
           {"title": "Failed sign in", "sub": "Unknown · Phoenix · Dec 29", "lead": iconbox("alert", "danger")}]),
    button("This wasn't me", "SecureAccount", "secondary"),
]), "trust", "All roles", "Recent sign ins and security changes.", "P1", data="Security events", states="", perm="Own account")
