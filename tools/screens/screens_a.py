from kit import *

S = {}  # name -> (canvas title, html)


def add(name, title, html):
    S[name] = (title, html)


# ---------- Row 8: Sign in and security ----------
add("SignIn", "30 Sign in", page("Sign in", "\n".join([
    topbar(back="Main"),
    '<img src="{{logo}}" alt="ProKribs" style="height: 36px; width: 144px; margin-top: 8px">',
    h1("Welcome back"),
    p("Sign in to see your season, trips and messages."),
    field("Email", "marcus@email.com", "email"),
    field("Password", "correcthorse12", "password"),
    '<a href="ForgotPassword.dc.html" style="align-self: flex-end; font-size: 14px; font-weight: 600">Forgot password?</a>',
    button("Sign in", "TwoStep"),
    '<div style="display: flex; align-items: center; gap: 12px; color: var(--pk-muted); font-size: 12px"><div style="flex: 1; height: 1px; background: var(--pk-line)"></div>or<div style="flex: 1; height: 1px; background: var(--pk-line)"></div></div>',
    button("Sign in with Face ID", "Home", "secondary", "faceid"),
    footer(note='New to ProKribs? <a href="SignUp.dc.html" style="font-weight: 600">Create an account</a>'),
])))

add("ForgotPassword", "30b Reset password", page("Reset password", "\n".join([
    topbar(back="SignIn"),
    hero("key"),
    h1("Reset your password"),
    p("Enter the email on your account. We'll send a link that works for 30 minutes."),
    field("Email", "marcus@email.com", "email"),
    banner("For your security", "We send the same message whether or not an account exists, so no one can check who is on ProKribs.", "accent", "shield"),
    footer(button("Send reset link", "SignIn")),
])))

add("SignInLocked", "31 Too many attempts", page("Too many attempts", "\n".join([
    topbar(close="SignIn"),
    hero("lock", "danger"),
    h1("Sign in paused"),
    p("There were 5 wrong passwords in a row, so we paused sign in on this account for 15 minutes to protect it."),
    card(f'<div style="display: flex; align-items: center; gap: 12px">{icon("clock", 22, "var(--pk-muted)")}<div style="flex: 1"><div style="font-size: 14px; font-weight: 600">Try again in</div><div style="font-size: 12px; color: var(--pk-muted)">Or reset your password now</div></div><div style="font: 800 28px Outfit, Inter, sans-serif">14:32</div></div>', pad="16px"),
    banner("Wasn't you?", "We emailed you about this. If you didn't try to sign in, reset your password and we'll sign out every device.", "warning", "alert"),
    footer(button("Reset password", "ForgotPassword"), button("Contact support", "Contact", "secondary")),
])))

add("TwoStep", "32 Two step code", page("Two step code", "\n".join([
    topbar(back="SignIn"),
    hero("shield"),
    h1("Enter your 6 digit code"),
    p("Open your authenticator app and enter the code for ProKribs. Admin accounts always need this step."),
    otp("5803"),
    '<label style="display: flex; align-items: center; gap: 10px; font-size: 14px"><input type="checkbox" checked style="width: 20px; height: 20px; accent-color: #268EF1">Trust this phone for 30 days</label>',
    '<a href="TwoStep.dc.html" style="font-size: 14px; font-weight: 600">Use a backup code instead</a>',
    footer(button("Verify", "Home")),
])))

add("Devices", "33 Signed in devices", page("Signed in devices", "\n".join([
    topbar("Signed in devices", back="Security"),
    p("Sign out anything you don't recognize. Signing out ends that session right away."),
    rows([
        ("iPhone 16 Pro", pill("This phone", "success"), {"icon": "phone", "sub": "Las Vegas, NV · Active now"}),
        ("MacBook Air, Safari", "Sign out", {"icon": "laptop", "sub": "Las Vegas, NV · 2 days ago", "tone": "danger"}),
        ("iPad, ProKribs app", "Sign out", {"icon": "phone", "sub": "Phoenix, AZ · 3 weeks ago", "tone": "danger"}),
    ]),
    banner("Sessions time out", "You're signed out after 30 days of no use, and after 15 minutes of no use on a shared computer.", "accent", "clock"),
    footer(button("Sign out all other devices", None, "secondary"), button("Change password", "ForgotPassword", "ghost")),
])))

add("NewSignInAlert", "34 New sign in alert", page("New sign in", "\n".join([
    topbar(close="Home"),
    hero("bell", "warning"),
    h1("New sign in to your account"),
    p("We noticed a sign in from a device we haven't seen before."),
    rows([("Device", "Chrome on Windows"), ("Location", "Dallas, TX (approximate)"), ("Time", "Today, 2:14 AM")]),
    footer(button("Yes, this was me", "Home", "secondary"), button("No, secure my account", "SecureAccount", "danger"),
           note="Securing your account signs out every device and asks you to reset your password."),
])))

add("SecureAccount", "34b Account secured", page("Account secured", "\n".join([
    topbar(close="Home"),
    hero("shield", "success"),
    h1("Your account is locked down"),
    p("Here's what we did. A ProKribs team member will follow up within 1 hour."),
    timeline([("Signed out every device", "Including the one in Dallas", "done"),
              ("Paused new bookings and payouts", "Until you reset your password", "done"),
              ("Reset your password", "Link sent to m•••••@email.com", "now"),
              ("Turn two step verification back on", "Recommended", "todo")]),
    footer(button("Reset password", "ForgotPassword"), button("Call support", "Support", "secondary")),
])))

add("SessionExpired", "35 Session timed out", page("Session timed out", "\n".join([
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">',
    hero("clock", "accent", 80),
    h1("You've been signed out", 28),
    p("For your security, we sign you out after a while with no activity. Your saved homes and trip are safe."),
    '</div>',
    '<div style="flex: 1"></div>',
    footer(button("Sign in again", "SignIn"), button("Use Face ID", "Home", "secondary", "faceid")),
])))

add("NoAccess", "36 No access", page("No access", "\n".join([
    topbar(back="Home"),
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">',
    hero("lock", "danger", 80),
    h1("You don't have access to this", 28),
    p("This page belongs to another member. If you followed a link someone sent you, ask them to share it through ProKribs."),
    '</div>',
    '<div style="flex: 1"></div>',
    footer(button("Go home", "Home"), note="Code 403. Attempts like this are logged to protect members."),
])))

# ---------- Row 9: Onboarding details ----------
add("EmailVerified", "37 Email confirmed", page("Email confirmed", "\n".join([
    '<div style="flex: 1"></div>',
    '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">',
    hero("check", "success", 80),
    h1("Email confirmed", 30),
    p("marcus@email.com is verified. Phone and email are both done."),
    '</div>',
    '<div style="flex: 1"></div>',
    footer(button("Continue to ID check", "VerifyID")),
])))

add("ResumeSignup", "38 Pick up where you left off", page("Resume signup", "\n".join([
    '<img src="{{logo}}" alt="ProKribs" style="height: 32px; width: 128px">',
    h1("Welcome back, Marcus"),
    p("You're 3 of 5 steps in. Everything you entered is saved."),
    timeline([("Account created", "Oct 21", "done"), ("Terms accepted", "Version 1.0", "done"),
              ("Phone and email verified", "Both confirmed", "done"), ("ID and selfie", "Takes about 2 minutes", "now"),
              ("Playing status", "League, team and proof", "todo")]),
    footer(button("Continue to ID check", "VerifyID"), button("Sign out", "Main", "ghost")),
])))

add("DuplicateAccount", "39 Already registered", page("Already registered", "\n".join([
    topbar(back="SignUp"),
    hero("user", "warning"),
    h1("This number is already on an account"),
    p("(702) •••-••41 belongs to an existing ProKribs account. Each person can only have one account."),
    card(f'<div style="display: flex; align-items: center; gap: 12px"><div style="width: 44px; height: 44px; border-radius: 50%; background: var(--pk-fill); display: flex; align-items: center; justify-content: center; font-weight: 700">M</div><div style="flex: 1"><div style="font-size: 14px; font-weight: 600">m•••••@email.com</div><div style="font-size: 12px; color: var(--pk-muted)">Created Oct 2026</div></div></div>', pad="14px"),
    footer(button("Sign in to that account", "SignIn"), button("Use a different number", "SignUp", "secondary"),
           note='Not yours? <a href="Contact.dc.html" style="font-weight: 600">Contact support</a>'),
])))

add("TeamInvite", "40 Team staff invite", page("Team invite", "\n".join([
    '<img src="{{logo}}" alt="ProKribs" style="height: 32px; width: 128px">',
    pill("Invitation", "accent"),
    h1("Join [Team] on ProKribs"),
    p("Jordan Lee invited you as a Team Housing Coordinator."),
    label("You'll be able to"),
    bullets(["See which players are housed, searching or not started", "Invite players to ProKribs", "Get alerts when a player's housing changes"]),
    label("You won't see"),
    bullets(["Payments, addresses or messages", "Players' ID documents"], "muted"),
    footer(button("Accept invite", "SignUp"), button("Decline", "Main", "secondary"), note="Invite expires in 7 days"),
])))

add("PolicyUpdate", "41 Updated terms", page("Updated terms", "\n".join([
    topbar(),
    hero("doc"),
    h1("We updated our terms"),
    p("Please review and accept to keep booking. Here's what changed on Jan 1, 2027."),
    card("".join([
        f'<div style="display: flex; gap: 10px; padding: 12px 0; border-bottom: 1px solid var(--pk-divider)">{pill("Changed", "warning")}<span style="font-size: 14px; line-height: 1.45">Cancellation window is now 14 days before move-in</span></div>',
        f'<div style="display: flex; gap: 10px; padding: 12px 0; border-bottom: 1px solid var(--pk-divider)">{pill("New", "accent")}<span style="font-size: 14px; line-height: 1.45">Trade or release early exit policy added</span></div>',
        f'<div style="display: flex; gap: 10px; padding: 12px 0">{pill("Clarified", "muted")}<span style="font-size: 14px; line-height: 1.45">How long we keep verification results</span></div>',
    ])),
    '<a href="LegalDoc.dc.html" style="font-size: 14px; font-weight: 600">Read the full Terms of Service, version 1.1</a>',
    '<label style="display: flex; align-items: flex-start; gap: 10px; font-size: 14px; line-height: 1.45"><input type="checkbox" style="width: 22px; height: 22px; margin: 0; accent-color: #268EF1; flex-shrink: 0">I have read and agree to the updated Terms of Service</label>',
    footer(button("Accept and continue", "Home"), note="We save the version, date and time you accept."),
])))

add("MoreInfoNeeded", "42 More info needed", page("More info needed", "\n".join([
    topbar(close="Home"),
    hero("doc", "warning"),
    h1("We need one more thing"),
    p("Your account is almost approved. Our team reviewed it and left this note:"),
    card(f'<div style="font-size: 14px; line-height: 1.5">"The contract page you uploaded is cut off at the top. Please upload a page that shows your name and the team name."</div><div style="font-size: 12px; color: var(--pk-muted); margin-top: 8px">ProKribs Review Team · Today</div>', pad="16px"),
    f'<button type="button" style="display: flex; align-items: center; gap: 12px; padding: 16px; border-radius: 14px; background: var(--pk-card); border: 1px dashed var(--pk-accent); color: var(--pk-text); text-align: left; font: 500 14px Inter, sans-serif">{icon("upload", 22, "var(--pk-accent-text)")}<span style="display: flex; flex-direction: column; gap: 2px">Upload a new document<span style="font-size: 12px; color: var(--pk-muted)">PDF or photo, up to 10 MB</span></span></button>',
    footer(button("Send for review", None, "disabled"), note="Usually reviewed within [review time]"),
])))
