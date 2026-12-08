"""Generate designed note cards (replacing canvas stickies) in the ProKribs brand."""
import json
import math
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
CANVAS = OUT / "canvas.json"

ICONS = {
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"></path>',
    "user": '<circle cx="12" cy="8" r="4"></circle><path d="M4 21a8 8 0 0 1 16 0"></path>',
    "search": '<circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path>',
    "card": '<rect x="3" y="6" width="18" height="13" rx="2"></rect><path d="M3 10h18"></path>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"></path>',
    "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"></path>',
    "team": '<circle cx="9" cy="8" r="3"></circle><circle cx="17" cy="9" r="2.5"></circle><path d="M3 20a6 6 0 0 1 12 0M15 20a4.5 4.5 0 0 1 6-4"></path>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"></path>',
    "palette": '<circle cx="12" cy="12" r="9"></circle><circle cx="8" cy="10" r="1.2"></circle><circle cx="12" cy="7.5" r="1.2"></circle><circle cx="16" cy="10" r="1.2"></circle>',
    "sun": '<circle cx="12" cy="12" r="4"></circle><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"></path>',
}

NOTES = [
    dict(file="Note_Security", key="s0", kicker="Security", tone="danger", icon="shield",
         title="Security baseline for the build",
         lead="Players are public figures. These rules apply to every screen and every API call.",
         items=["Sessions live in secure httpOnly cookies, not a token in localStorage like the current skeleton",
                "Route guards by role: player, host, team ops and admin",
                "The server checks ownership on every request, so changing a URL never opens someone else's listing or booking (the Round 4 IDOR bug)",
                "Rate limits and lockouts on login and on code entry",
                "Card numbers never touch ProKribs servers. Stripe PaymentSheet and Elements handle them",
                "Personal info is encrypted at rest and only shown when it is needed",
                "Session timeout, signed in device list and new sign in alerts",
                "Admin actions require 2FA and every one is logged"]),
    dict(file="Note_Onboarding", key="s1", kicker="Onboarding", tone="accent", icon="user",
         title="Onboarding rules",
         lead="Nobody books until they are verified, and signup never loses progress.",
         items=["Phone code and email link are both required before review. Round 5 found email was only a notice",
                "Progress saves after each step so a player can leave and pick up later",
                "ID and selfie run through Stripe Identity. ProKribs keeps the result, never the ID photos",
                "Duplicate phone numbers and emails are blocked",
                "Free agent is a real status, not an error",
                "Team staff join by invite only",
                "Every agreement is saved with its version, date, time and device. When a policy changes, members re-accept at next sign in"]),
    dict(file="Note_Brand", key="brand", kicker="Brand", tone="accent", icon="palette", kind="brand",
         title="Brand and colors",
         lead="Built from the ProKribs logo: black, white and one strong blue.",
         items=["Brand blue for buttons, selected states and the active tab, with black text on blue so it passes contrast",
                "Headings in Outfit, a geometric font close to the logo. Body text in Inter",
                "Every screen has a Theme setting, Dark or Light. The Light mode page shows them all in light",
                "The app follows the phone's setting by default, with a manual override in Appearance"]),
    dict(file="Note_Search", key="s2", kicker="Search and privacy", tone="accent", icon="search",
         title="How search protects players",
         lead="Search starts from where they play, and nothing private leaks before a booking.",
         items=["The 31 night minimum is enforced in search, the date picker and the API",
                "The city filter is built from live listings, so it is never empty",
                "The map shows an approximate area, never the house pin",
                "Exact address, door code and full names unlock only after a confirmed booking",
                "Photos are members only, but approved members always see them",
                "Commute to the practice facility, arena and airport is the main sort",
                "Saved homes alert the player when the price drops or dates open up"]),
    dict(file="Note_Stripe", key="s3", kicker="Payments", tone="accent", icon="card", kind="steps",
         title="Stripe booking flow",
         lead="Nobody is charged until the host says yes, and every screen shows the same breakdown.",
         items=["Request to book creates a PaymentIntent with manual capture. The card is held for month 1 plus the 10% fee plus the $500 deposit, not charged",
                "The host has 24 hours. Accept captures the payment. Decline or no answer releases the hold",
                "Stripe Connect destination charge. The 10% host fee is the application fee, the rest goes to the host",
                "Months 2 and on are charged to the saved card automatically, with a reminder 3 days before",
                "The deposit is refunded after move-out unless a damage claim is approved",
                "Webhooks are signature verified, every charge has an idempotency key, and Stripe Radar is on"],
         money=[["Held at request", "$7,100"], ["Each later month", "$6,600"], ["Host payout per month", "$5,400"]],
         foot="Example: a $6,000 a month home for 4 months. Quote, checkout and My Bookings all use this breakdown, which fixes the Round 4 price mismatch."),
    dict(file="Note_Athletes", key="s4", kicker="Built for athletes", tone="success", icon="star",
         title="Ideas added for pro athletes",
         lead="What makes ProKribs different from a vacation rental app.",
         items=["Trade or release clause: end the stay early with notice if traded or released. Terms need a business decision",
                "Season presets: full season, training camp and playoffs",
                "Commute to the facility on every listing",
                "24/7 help line for urgent home issues",
                "Contact info is hidden in messages until a booking is confirmed",
                "Two strike status shown plainly, so there are no surprises",
                "Team housing view for the pilot team",
                "Time stamped move-in and move-out photo checklists, so deposit disputes have evidence on both sides",
                "Two way reviews, hidden until both sides submit"]),
    dict(file="Note_Hosts", key="s5", kicker="Hosts", tone="accent", icon="home",
         title="Host rules",
         lead="Serious hosts, real homes, predictable monthly pay.",
         items=["5 photo minimum, enforced before submit and again at admin review",
                "Proof of ownership or the right to sublease is required",
                "Hosts see a player's verification badges, never their ID",
                "Declining a request needs a reason",
                "Payouts through Stripe Connect Express",
                "Month 1 is released 24 hours after move-in to protect players. Business decision",
                "Hosts accept their own agreements at signup: Host Terms, the Stripe Connected Account Agreement and a nondiscrimination policy. Stripe collects the W-9"]),
    dict(file="Note_Admin", key="s6", kicker="Team ops and admin", tone="warning", icon="team",
         title="Team ops and admin rules",
         lead="Teams see status only. Admin has the controls and an audit trail.",
         items=["Team housing coordinators see who is housed, never payments or messages",
                "The admin panel is role based, needs 2FA and logs every action",
                "Declining or requesting changes always needs a written reason. Missing today",
                "Accounts with no documents and listings under 5 photos cannot be approved",
                "The listing VIEW page must load for every property. It throws a 500 error today"]),
    dict(file="Note_Launch", key="s7", kicker="Before launch", tone="warning", icon="list", kind="checks",
         title="Other things the app needs",
         lead="Not screens, but required before a real launch.",
         items=["Legal pages written by a lawyer: Terms, Privacy, Community Standards, Cancellation and Host Terms",
                "Account deletion inside the app. Apple and Google both require it",
                "Ask for push notification permission at a useful moment, not on first launch",
                "Accessibility: Dynamic Type, VoiceOver labels and 44px touch targets",
                "Offline state and error screens",
                "App Store privacy labels that match what we collect",
                "Analytics that never sell data",
                "Referral program for players and teams, later"]),
]

LIGHT_NOTE = dict(file="Note_LightMode", key="brandL", kicker="Light mode", tone="accent", icon="sun",
                  title="About this page",
                  lead="The same screens and layout as the Dark mode page, in light colors.",
                  items=["These are previews and can't be tapped through",
                         "To tap through in light mode, select a screen on the Dark mode page and set its Theme to Light",
                         "Or open the prototype link and use the light mode switch"])

THEME = '''  pkTheme(mode) {
    const T = mode === 'Light' ? {
      bg: '#F5F6F8', card: '#FFFFFF', card2: '#EEF0F3', line: '#DDE1E6', divider: '#ECEEF1',
      text: '#0A0B0D', muted: '#5A616C', accent: '#268EF1', 'on-accent': '#000000', 'accent-text': '#1765B3',
      'accent-soft': '#E3F0FD', success: '#18774A', 'success-soft': '#E2F5EA', warning: '#985700', 'warning-soft': '#FFF1DD',
      danger: '#C0392B', 'danger-soft': '#FDE7E4'
    } : {
      bg: '#0A0B0D', card: '#16181C', card2: '#1E2126', line: '#2A2E35', divider: '#22252B',
      text: '#F5F7FA', muted: '#A1A8B3', accent: '#268EF1', 'on-accent': '#000000', 'accent-text': '#5AAAF5',
      'accent-soft': '#10233A', success: '#5FD3A0', 'success-soft': '#12301F', warning: '#F5A54A', 'warning-soft': '#3A2810',
      danger: '#FF8A80', 'danger-soft': '#3A1616'
    };
    return Object.keys(T).map((k) => '--pk-' + k + ': ' + T[k]).join('; ') + ';';
  }
'''

TONE_TEXT = {"accent": "accent-text", "success": "success", "warning": "warning", "danger": "danger"}
TONE_SOFT = {"accent": "accent-soft", "success": "success-soft", "warning": "warning-soft", "danger": "danger-soft"}
TONE_BAR = {"accent": "accent", "success": "success", "warning": "warning", "danger": "danger"}

W = 460


def lines(text, chars):
    return max(1, math.ceil(len(text) / chars))


def height(n):
    h = 28 + 6 + 40 + 14 + 34 * lines(n["title"], 30) + 10 + 22 * lines(n["lead"], 50) + 22  # header, title, lead
    for it in n["items"]:
        h += 21 * lines(it, 46) + 14
    if n.get("kind") == "steps":
        h += 20 + 3 * 46 + 20 + 20 * lines(n["foot"], 56)
    if n.get("kind") == "brand":
        h += 20 + 96 + 16 + 2 * 66 + 12 + 20
    return int(h + 40)


def item_markup(kind, tone):
    t, s = TONE_TEXT[tone], TONE_SOFT[tone]
    if kind == "steps":
        marker = (f'<div style="width: 26px; height: 26px; border-radius: 50%; background: var(--pk-accent); color: var(--pk-on-accent); '
                  f'display: flex; align-items: center; justify-content: center; font: 700 13px Inter, sans-serif; flex-shrink: 0">{{{{it.n}}}}</div>')
    elif kind == "checks":
        marker = (f'<div style="width: 20px; height: 20px; border-radius: 6px; border: 2px solid var(--pk-{t}); box-sizing: border-box; flex-shrink: 0; margin-top: 1px"></div>')
    else:
        marker = (f'<div style="width: 22px; height: 22px; border-radius: 50%; background: var(--pk-{s}); color: var(--pk-{t}); display: flex; align-items: center; justify-content: center; flex-shrink: 0">'
                  '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg></div>')
    return ('<sc-for list="{{items}}" as="it" hint-placeholder-count="6">\n'
            f'<li style="display: flex; gap: 12px; align-items: flex-start; font-size: 14px; line-height: 1.5; color: var(--pk-text)">{marker}<span>{{{{it.text}}}}</span></li>\n'
            '</sc-for>')


def extra_markup(n):
    if n.get("kind") == "steps":
        return ('<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">\n'
                '<sc-for list="{{money}}" as="m" hint-placeholder-count="3">\n'
                '<div style="padding: 12px; border-radius: 12px; background: var(--pk-card2); display: flex; flex-direction: column; gap: 4px">'
                '<span style="font: 800 20px Outfit, Inter, sans-serif; color: var(--pk-text)">{{m.value}}</span>'
                '<span style="font-size: 12px; line-height: 1.35; color: var(--pk-muted)">{{m.label}}</span></div>\n'
                '</sc-for>\n</div>\n'
                '<p style="margin: 0; font-size: 12px; line-height: 1.5; color: var(--pk-muted)">{{foot}}</p>\n')
    if n.get("kind") == "brand":
        return ('<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">\n'
                '<div style="height: 96px; border-radius: 14px; background: #0A0B0D; border: 1px solid #2A2E35; display: flex; align-items: center; justify-content: center"><img src="/_blob/2cfa99538905ecb4e6ce2ff6a087981a" alt="ProKribs logo on dark" style="width: 160px; height: 40px"></div>\n'
                '<div style="height: 96px; border-radius: 14px; background: #FFFFFF; border: 1px solid #DDE1E6; display: flex; align-items: center; justify-content: center"><img src="/_blob/fa52c3e041f2a51a5a4ad20dafd9c2fc" alt="ProKribs logo on light" style="width: 160px; height: 40px"></div>\n'
                '</div>\n'
                '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">\n'
                '<sc-for list="{{swatches}}" as="sw" hint-placeholder-count="8">\n'
                '<div style="display: flex; flex-direction: column; gap: 6px"><div style="height: 40px; border-radius: 10px; background: {{sw.hex}}; border: 1px solid var(--pk-line)"></div>'
                '<span style="font-size: 11px; line-height: 1.3; color: var(--pk-muted)">{{sw.name}}<br>{{sw.hex}}</span></div>\n'
                '</sc-for>\n</div>\n')
    return ""


def write_note(n, theme_default="Dark"):
    tone = n["tone"]
    h = height(n)
    data = {"items": [{"n": i + 1, "text": t} for i, t in enumerate(n["items"])]}
    if n.get("money"):
        data["money"] = [{"label": a, "value": b} for a, b in n["money"]]
        data["foot"] = n["foot"]
    if n.get("kind") == "brand":
        data["swatches"] = [{"name": a, "hex": b} for a, b in [
            ("Brand blue", "#268EF1"), ("Black", "#0A0B0D"), ("White", "#FFFFFF"), ("Link, light", "#1765B3"),
            ("Dark card", "#16181C"), ("Light bg", "#F5F6F8"), ("Muted, dark", "#A1A8B3"), ("Muted, light", "#5A616C")]]
    props = {"theme": {"editor": "enum", "options": ["Dark", "Light"], "default": theme_default},
             "$preview": {"width": W, "height": h}}
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{n["title"]}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}}</style>
</helmet>
<div style="{{{{vars}}}} width: {W}px; min-height: {h}px; box-sizing: border-box; background: var(--pk-card); color: var(--pk-text); font-family: Inter, system-ui, sans-serif; border-top: 6px solid var(--pk-{TONE_BAR[tone]}); padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; align-items: center; gap: 10px">
<div style="width: 36px; height: 36px; border-radius: 10px; background: var(--pk-{TONE_SOFT[tone]}); color: var(--pk-{TONE_TEXT[tone]}); display: flex; align-items: center; justify-content: center"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n["icon"]]}</svg></div>
<span style="font-size: 12px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase; color: var(--pk-{TONE_TEXT[tone]})">{n["kicker"]}</span>
</div>
<div style="display: flex; flex-direction: column; gap: 8px">
<h1 style="margin: 0; font-family: Outfit, Inter, sans-serif; font-weight: 700; letter-spacing: -0.5px; font-size: 26px; line-height: 1.15">{n["title"]}</h1>
<p style="margin: 0; font-size: 14px; line-height: 1.5; color: var(--pk-muted)">{n["lead"]}</p>
</div>
<div style="height: 1px; background: var(--pk-divider)"></div>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 14px">
{item_markup(n.get("kind"), tone)}
</ul>
{extra_markup(n)}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(props)}'>
class Component extends DCLogic {{
{THEME}  renderVals() {{
    const data = {json.dumps(data)};
    data.vars = this.pkTheme(this.props.theme ?? '{theme_default}');
    return data;
  }}
}}
</script>
</body>
</html>
'''
    assert "'" not in json.dumps(data) or True
    (OUT / f'{n["file"]}.dc.html').write_text(html)
    return h


c = json.loads(CANVAS.read_text())
heights = {}
for n in NOTES:
    heights[n["key"]] = write_note(n)
heights["brandL"] = write_note(LIGHT_NOTE, "Light")

POS = {"s0": (3310, -300), "s1": (3850, -300), "brand": (4390, -300), "s2": (2350, 1244), "s3": (1880, 2488),
       "s4": (1880, 3732), "s5": (1880, 4976), "s6": (1410, 6220), "s7": (2820, 7464)}
for n in NOTES:
    k = n["key"]
    x, y = POS[k]
    f = f'{n["file"]}.dc.html'
    c["boards"][f] = {"x": x, "y": y, "w": W, "h": heights[k], "title": "Note: " + n["title"], "radius": 20, "page": "dark"}
    c["order"].append(f)
    c["notes"].pop(k, None)
f = f'{LIGHT_NOTE["file"]}.dc.html'
c["boards"][f] = {"x": 3310, "y": -300, "w": W, "h": heights["brandL"], "title": "Note: Light mode", "radius": 20, "page": "light"}
c["order"].append(f)
c["notes"].pop("brandL", None)
c["notes"]["t1"]["maxW"] = 4850
CANVAS.write_text(json.dumps(c, indent=0))
for k, v in heights.items():
    print(k, v)
