"""ProKribs design kit v2: everything in kit.py plus navigation, interactivity, art and state patterns."""
import json
from kit import (THEME_METHOD, ICON, TONE, icon, topbar, hero, h1, p, label, card, rows, button, footer,  # noqa: F401
                 banner, pill, field, textarea, select, otp, choices, photos, timeline, toggle, bullets)
from finance import BOOKINGS, summary_lines, money, DEPOSIT  # noqa: F401

ICON.update({
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"></path>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"></rect><path d="M3 10h18M8 3v4M16 3v4"></path>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"></path><path d="M9 8h6M9 12h6"></path>',
    "pen": '<path d="M4 20l4-1 11-11-3-3L5 16z"></path><path d="M14 6l3 3"></path>',
    "share": '<path d="M12 3v12M7 8l5-5 5 5M5 14v6h14v-6"></path>',
    "download": '<path d="M12 4v12M7 11l5 5 5-5M5 20h14"></path>',
    "plus": '<path d="M12 5v14M5 12h14"></path>',
    "filter": '<path d="M4 6h16M7 12h10M10 18h4"></path>',
    "dots": '<path d="M5 12h.01M12 12h.01M19 12h.01"></path>',
    "users": '<circle cx="9" cy="8" r="3"></circle><circle cx="17" cy="9" r="2.5"></circle><path d="M3 20a6 6 0 0 1 12 0M15 20a4.5 4.5 0 0 1 6-4"></path>',
    "building": '<path d="M4 21V5l8-2v18M12 21V9l8 2v10M8 8h.01M8 12h.01M8 16h.01M16 14h.01M16 17h.01"></path>',
    "map": '<path d="M9 4l-6 2v14l6-2 6 2 6-2V4l-6 2z"></path><path d="M9 4v14M15 6v14"></path>',
    "pin": '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"></path><circle cx="12" cy="9" r="2.5"></circle>',
    "plane": '<path d="M2 16l20-8-6 12-3-5z"></path><path d="M13 15l9-7"></path>',
    "truck": '<path d="M2 6h12v10H2zM14 10h4l4 4v2h-8z"></path><circle cx="6" cy="18" r="2"></circle><circle cx="17" cy="18" r="2"></circle>',
    "sofa": '<path d="M4 11V8a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v3M2 12a2 2 0 0 1 4 0v3h12v-3a2 2 0 0 1 4 0v6H2z"></path>',
    "plug": '<path d="M9 3v5M15 3v5M6 8h12v4a6 6 0 0 1-12 0zM12 18v3"></path>',
    "sparkle": '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"></path>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"></path><circle cx="12" cy="12" r="3"></circle>',
    "ban": '<circle cx="12" cy="12" r="9"></circle><path d="M6 6l12 12"></path>',
    "inbox": '<path d="M3 13l3-8h12l3 8v6H3z"></path><path d="M3 13h5l1 3h6l1-3h5"></path>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"></path>',
    "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"></path>',
    "compare": '<path d="M4 4h7v16H4zM13 4h7v16h-7z"></path>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5M12 7v5l3 2"></path>',
    "tool": '<path d="M14 6a4 4 0 0 0 5 5L11 19a2.8 2.8 0 0 1-4-4z"></path>',
    "settings": '<circle cx="12" cy="12" r="3"></circle><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"></path>',
    "umbrella": '<path d="M2 12a10 10 0 0 1 20 0zM12 12v7a2 2 0 0 0 4 0"></path>',
    "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8"></path>',
    "sun": '<circle cx="12" cy="12" r="4"></circle><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"></path>',
})

STATUS = {  # status word -> tone
    "Draft": "muted", "Pending": "warning", "Pending signature": "warning", "Signed": "success", "Expired": "danger",
    "Rejected": "danger", "Active": "success", "Paid": "success", "Scheduled": "accent", "Upcoming": "muted",
    "Failed": "danger", "Refunded": "accent", "Open": "warning", "Resolved": "success", "In progress": "accent",
    "Approved": "success", "Declined": "danger", "Suspended": "danger", "Verified": "success", "Unverified": "muted",
    "Under review": "warning", "Live": "success", "Paused": "muted", "Needs changes": "warning", "Confirmed": "success",
    "Completed": "muted", "Cancelled": "muted", "Disputed": "danger", "Requested": "warning", "Assigned": "accent",
    "Housed": "success", "Searching": "warning", "Not started": "muted", "Invited": "accent", "Escalated": "danger",
    "Urgent": "danger", "Routine": "accent", "Emergency": "danger", "Proposed": "accent", "Due": "warning", "Released": "success",
}


def status(word):
    return pill(word, STATUS.get(word, "muted"))


def pending(text="Decision pending"):
    return pill(text, "warning")


def verified_badge(ok=True, text=None):
    if ok:
        return (f'<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 12px; font-weight: 600; color: var(--pk-accent-text)">'
                f'{icon("shield", 13, sw=2.5)}{text or "Verified"}</span>')
    return (f'<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 12px; font-weight: 600; color: var(--pk-muted)">'
            f'{icon("clock", 13, sw=2.5)}{text or "Not verified yet"}</span>')


def future_ribbon(text="Proposed feature, pending commercial and legal approval"):
    return (f'<div style="display: flex; align-items: center; gap: 8px; padding: 8px 12px; border-radius: 10px; background: var(--pk-accent-soft); '
            f'color: var(--pk-accent-text); font-size: 12px; font-weight: 600">{icon("sparkle", 14)}{text}</div>')


def demo_note(text="Demonstration content pending legal approval"):
    return (f'<div style="display: flex; align-items: center; gap: 8px; padding: 8px 12px; border-radius: 10px; background: var(--pk-warning-soft); '
            f'color: var(--pk-warning); font-size: 12px; font-weight: 600">{icon("doc", 14)}{text}</div>')


# ---------- property illustrations (CSS only, theme independent) ----------
ART = {
    "living": ("#E9DCC9", "#C9B497", "#8C6E52", "#4E6E8E"),
    "kitchen": ("#EDEBE6", "#CFC9BF", "#6F7B86", "#2F3A44"),
    "bedroom": ("#DCD5E6", "#B6AECB", "#6D5E87", "#2E2A3A"),
    "exterior": ("#9CC7EB", "#E7D9C2", "#8A7660", "#3E5C3A"),
    "pool": ("#8EC6EA", "#E6DCCB", "#2E9AD0", "#3A6B48"),
    "gym": ("#D9DDE2", "#AEB6BF", "#3B4148", "#1D2125"),
    "bath": ("#E3EEF0", "#BFD3D6", "#7B9FA6", "#2F4A50"),
    "townhome": ("#A8CFEA", "#D9CBB5", "#9B7F64", "#4A6A42"),
}


def art(kind="living", h=150, radius=16, label_text=None, extra=""):
    wall, floor, accent, deep = ART[kind]
    if kind in ("exterior", "pool", "townhome"):
        inner = (f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 38%; background: {deep}"></div>'
                 f'<div style="position: absolute; left: 18%; bottom: 30%; width: 64%; height: 42%; background: {floor}; border-radius: 4px"></div>'
                 f'<div style="position: absolute; left: 12%; bottom: 70%; width: 76%; height: 0; border-left: 20px solid transparent; border-right: 20px solid transparent; border-bottom: 18px solid {accent}"></div>'
                 f'<div style="position: absolute; left: 26%; bottom: 40%; width: 14%; height: 18%; background: #F4E6B8; opacity: 0.9"></div>'
                 f'<div style="position: absolute; left: 60%; bottom: 40%; width: 14%; height: 18%; background: #F4E6B8; opacity: 0.9"></div>'
                 + (f'<div style="position: absolute; left: 8%; right: 8%; bottom: 8%; height: 16%; background: {accent}; border-radius: 6px"></div>' if kind == "pool" else ""))
        bg = f"linear-gradient(180deg, {wall} 0%, #DCEBF5 62%)"
    else:
        inner = (f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 34%; background: linear-gradient(180deg, {floor}, {accent})"></div>'
                 f'<div style="position: absolute; right: 10%; top: 14%; width: 30%; height: 40%; background: linear-gradient(160deg, #FFFFFF, #E8F2FA); border: 4px solid {floor}; opacity: 0.9"></div>'
                 f'<div style="position: absolute; left: 8%; bottom: 22%; width: 46%; height: 22%; background: {deep}; border-radius: 10px 10px 4px 4px"></div>'
                 f'<div style="position: absolute; left: 12%; bottom: 36%; width: 12%; height: 10%; background: {accent}; border-radius: 4px"></div>')
        bg = f"linear-gradient(180deg, {wall}, {floor})"
    lab = (f'<div style="position: absolute; left: 10px; bottom: 10px; padding: 4px 8px; border-radius: 8px; background: rgba(0,0,0,0.55); '
           f'color: #FFFFFF; font-size: 11px; font-weight: 600">{label_text}</div>') if label_text else ""
    return (f'<div role="img" aria-label="{kind} photo" style="position: relative; overflow: hidden; height: {h}px; border-radius: {radius}px; '
            f'background: {bg}; flex-shrink: 0{extra}">{inner}{lab}</div>')


def map_art(h=220, pins=()):
    grid = ("repeating-linear-gradient(0deg, transparent 0 38px, var(--pk-line) 38px 40px), "
            "repeating-linear-gradient(90deg, transparent 0 54px, var(--pk-line) 54px 56px)")
    out = [f'<div role="img" aria-label="Map" style="position: relative; height: {h}px; border-radius: 16px; overflow: hidden; background: {grid}, var(--pk-card2)">',
           '<div style="position: absolute; left: -10%; top: 46%; width: 120%; height: 10px; background: var(--pk-fill); transform: rotate(-12deg)"></div>']
    for x, y, txt, kind in pins:
        if kind == "area":
            out.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: 100px; height: 100px; border-radius: 50%; background: rgba(38,142,241,0.14); border: 1px solid rgba(38,142,241,0.55)"></div>')
        elif kind == "place":
            out.append(f'<div style="position: absolute; left: {x}px; top: {y}px; display: flex; align-items: center; gap: 6px; padding: 6px 10px; border-radius: 999px; background: var(--pk-bg); border: 1px solid var(--pk-accent-text); color: var(--pk-accent-text); font-size: 11px; font-weight: 600">{icon("pin", 12)}{txt}</div>')
        else:
            bgc = "var(--pk-accent)" if kind == "price-on" else "var(--pk-text)"
            fc = "var(--pk-on-accent)" if kind == "price-on" else "var(--pk-bg)"
            out.append(f'<div style="position: absolute; left: {x}px; top: {y}px; padding: 6px 10px; border-radius: 999px; background: {bgc}; color: {fc}; font-size: 12px; font-weight: 700">{txt}</div>')
    out.append('</div>')
    return "".join(out)


# ---------- layout pieces ----------
def stat(value, lab, tone=None, href=None, sub=None):
    vc = f"var(--pk-{TONE[tone][0]})" if tone else "var(--pk-text)"
    s = f'<span style="font-size: 11px; color: var(--pk-muted)">{sub}</span>' if sub else ""
    inner = (f'<span style="font: 800 22px Outfit, Inter, sans-serif; color: {vc}">{value}</span>'
             f'<span style="font-size: 12px; color: var(--pk-muted); line-height: 1.3">{lab}</span>{s}')
    st = "padding: 14px; border-radius: 16px; background: var(--pk-card); border: 1px solid var(--pk-line); display: flex; flex-direction: column; gap: 4px; color: var(--pk-text); min-width: 0"
    return f'<a href="{href}.dc.html" style="{st}">{inner}</a>' if href else f'<div style="{st}">{inner}</div>'


def grid(items, cols=2, gap=10):
    return f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: {gap}px">{"".join(items)}</div>'


def hstack(items, gap=10, extra=""):
    return f'<div style="display: flex; align-items: center; gap: {gap}px{extra}">{"".join(items)}</div>'


def section(title, link_text=None, href=None):
    lk = f'<a href="{href}.dc.html" style="font-size: 13px; font-weight: 600">{link_text}</a>' if href else ""
    return f'<div style="display: flex; align-items: center; justify-content: space-between">{label(title)}{lk}</div>'


def avatar(initials, size=40, tone=None):
    bg = f"var(--pk-{TONE[tone][1]})" if tone else "var(--pk-fill)"
    fc = f"var(--pk-{TONE[tone][0]})" if tone else "var(--pk-text)"
    return (f'<div style="width: {size}px; height: {size}px; border-radius: 50%; background: {bg}; color: {fc}; display: flex; align-items: center; '
            f'justify-content: center; font-weight: 700; font-size: {max(11, size // 3)}px; flex-shrink: 0">{initials}</div>')


def item(title, sub="", right="", href=None, lead=None, last=False):
    """List row with optional leading element (avatar, art or icon box)."""
    border = "" if last else "border-bottom: 1px solid var(--pk-divider); "
    rt = f'<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 4px; flex-shrink: 0">{right}</div>' if right else ""
    sb = f'<span style="font-size: 12px; color: var(--pk-muted); line-height: 1.35">{sub}</span>' if sub else ""
    chev = icon("chev", 16, "var(--pk-muted)") if href else ""
    inner = (f'{lead or ""}<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
             f'<span style="font-size: 14px; font-weight: 600; color: var(--pk-text)">{title}</span>{sb}</span>{rt}{chev}')
    st = f"display: flex; align-items: center; gap: 12px; padding: 12px 0; min-height: 44px; {border}color: var(--pk-text)"
    return f'<a href="{href}.dc.html" style="{st}">{inner}</a>' if href else f'<div style="{st}">{inner}</div>'


def items(rowlist):
    """rowlist of dicts for item(); wraps in a card."""
    out = []
    for i, r in enumerate(rowlist):
        out.append(item(r.get("title"), r.get("sub", ""), r.get("right", ""), r.get("href"), r.get("lead"), i == len(rowlist) - 1))
    return card("".join(out), pad="0 14px")


def iconbox(name, tone=None, size=36):
    bg = f"var(--pk-{TONE[tone][1]})" if tone else "var(--pk-card2)"
    fc = f"var(--pk-{TONE[tone][0]})" if tone else "var(--pk-text)"
    return (f'<div style="width: {size}px; height: {size}px; border-radius: 10px; background: {bg}; color: {fc}; display: flex; align-items: center; '
            f'justify-content: center; flex-shrink: 0">{icon(name, size // 2)}</div>')


def thumb(kind, size=56):
    return art(kind, size, 12, extra=f"; width: {size}px")


def finsummary(bid="PK-1042", view="athlete", title=None, highlight=("Amount due today", "Expected payout")):
    b = BOOKINGS[bid]
    out = []
    lines = summary_lines(b, view)
    for i, (k, v) in enumerate(lines):
        strong = k in highlight or k == "Total stay cost"
        fw = "700" if strong else "400"
        kc = "var(--pk-text)" if strong else "var(--pk-muted)"
        vc = "var(--pk-accent-text)" if k in highlight else "var(--pk-text)"
        border = "border-bottom: 1px solid var(--pk-divider); " if i < len(lines) - 1 else ""
        out.append(f'<div style="display: flex; justify-content: space-between; gap: 12px; padding: 6px 0; {border}font-size: 13px">'
                   f'<span style="color: {kc}; font-weight: {fw}">{k}</span><span style="text-align: right; font-weight: {fw}; color: {vc}">{v}</span></div>')
    head = (f'<div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0 4px"><span style="font-size: 12px; font-weight: 600; '
            f'letter-spacing: 1px; text-transform: uppercase; color: var(--pk-muted)">{title or "Payment summary"}</span><span style="font-size: 12px; color: var(--pk-muted)">{b.id}</span></div>')
    return card(head + "".join(out), pad="0 16px 4px")


def bars(values, labels, h=110, highlight=None, fmt=None):
    mx = max(values) or 1
    cols = []
    for i, (v, lab) in enumerate(zip(values, labels)):
        bh = max(4, int((h - 22) * v / mx))
        c = "var(--pk-accent)" if (highlight is None or i == highlight) else "var(--pk-fill)"
        val = f'<span style="font-size: 10px; color: var(--pk-muted)">{fmt(v) if fmt else ""}</span>' if fmt else ""
        cols.append(f'<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 4px; height: {h}px">{val}'
                    f'<div style="width: 70%; height: {bh}px; border-radius: 6px 6px 2px 2px; background: {c}"></div>'
                    f'<span style="font-size: 11px; color: var(--pk-muted)">{lab}</span></div>')
    return f'<div role="img" aria-label="Bar chart" style="display: flex; gap: 6px; align-items: flex-end">{"".join(cols)}</div>'


def progress(pct_value, tone="accent", h=8):
    c = f"var(--pk-{'accent' if tone == 'accent' else TONE[tone][0]})"
    return (f'<div style="height: {h}px; border-radius: {h // 2}px; background: var(--pk-fill); overflow: hidden">'
            f'<div style="width: {pct_value}%; height: {h}px; background: {c}"></div></div>')


def kv(k, v):
    return (f'<div style="display: flex; justify-content: space-between; gap: 12px; font-size: 14px"><span style="color: var(--pk-muted)">{k}</span>'
            f'<span style="text-align: right">{v}</span></div>')


def searchbar(placeholder="Search", key=None):
    if key:
        inp = (f'<input aria-label="{placeholder}" placeholder="{placeholder}" value="{{{{{key}}}}}" onInput="{{{{set_{key}}}}}" '
               f'style="flex: 1; min-width: 0; border: 0; background: transparent; color: var(--pk-text); font: 400 15px Inter, sans-serif; outline: none">')
    else:
        inp = (f'<input aria-label="{placeholder}" placeholder="{placeholder}" style="flex: 1; min-width: 0; border: 0; background: transparent; '
               f'color: var(--pk-text); font: 400 15px Inter, sans-serif; outline: none">')
    return (f'<label style="display: flex; align-items: center; gap: 10px; height: 46px; padding: 0 14px; border-radius: 14px; background: var(--pk-card); '
            f'border: 1px solid var(--pk-line)">{icon("search", 18, "var(--pk-muted)")}{inp}</label>')


def signature_pad(key="signed"):
    return (f'<div style="position: relative; height: 130px; border-radius: 14px; border: 1px dashed var(--pk-line); background: var(--pk-card); overflow: hidden">'
            f'<sc-if value="{{{{{key}_1}}}}" hint-placeholder-val="{{{{ false }}}}"><svg role="img" aria-label="Signature" viewBox="0 0 300 100" style="position: absolute; inset: 10px 20px; width: calc(100% - 40px); height: 90px">'
            f'<path d="M10 70 C 40 10, 60 90, 90 50 S 140 20, 160 60 S 210 80, 230 40 S 270 50, 290 45" fill="none" stroke="var(--pk-text)" stroke-width="3" stroke-linecap="round"></path></svg></sc-if>'
            f'<sc-if value="{{{{{key}_0}}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{set_{key}_1}}}}" style="position: absolute; inset: 0; border: 0; background: transparent; '
            f'color: var(--pk-muted); font: 500 14px Inter, sans-serif">Tap to sign with your finger</button></sc-if>'
            f'<div style="position: absolute; left: 20px; right: 20px; bottom: 22px; height: 1px; background: var(--pk-line)"></div></div>')


def calendar(month="February 2027", start_dow=1, days=28, key="day", sel=None, blocked=(), booked=(), default=None):
    """Interactive month grid: tapping a day selects it (state key)."""
    hdr = "".join(f'<div style="text-align: center; font-size: 11px; color: var(--pk-muted)">{d}</div>' for d in "SMTWTFS")
    cells = ['<div></div>'] * start_dow
    for d in range(1, days + 1):
        if d in blocked:
            cells.append(f'<div style="height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 13px; color: var(--pk-muted); text-decoration: line-through; background: var(--pk-card2)">{d}</div>')
        elif d in booked:
            cells.append(f'<div style="height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 600; background: var(--pk-accent-soft); color: var(--pk-accent-text)">{d}</div>')
        else:
            cells.append(f'<button type="button" onClick="{{{{set_{key}_{d}}}}}" style="height: 38px; border-radius: 10px; border: 0; font: 600 13px Inter, sans-serif; '
                         f'background: {{{{{key}_{d}_bg}}}}; color: {{{{{key}_{d}_fg}}}}">{d}</button>')
    body = f'<div style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 4px">{hdr}{"".join(cells)}</div>'
    head = (f'<div style="display: flex; align-items: center; justify-content: space-between"><button type="button" aria-label="Previous month" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--pk-muted)">{icon("back", 18)}</button>'
            f'<span style="font-weight: 600">{month}</span><button type="button" aria-label="Next month" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--pk-muted)">{icon("chev", 18)}</button></div>')
    return card(head + body, pad="10px 12px 14px"), ("cal", key, days, default if default is not None else (sel or 0))


def segtabs(key, labels, n_default=0):
    """Segmented control bound to state key; panels shown with panel()."""
    btns = []
    for i, lab in enumerate(labels):
        btns.append(f'<button type="button" onClick="{{{{set_{key}_{i}}}}}" style="flex: 1; height: 38px; border: 0; border-radius: 10px; '
                    f'background: {{{{{key}_{i}_bg}}}}; color: {{{{{key}_{i}_fg}}}}; font: 600 13px Inter, sans-serif; white-space: nowrap; padding: 0 8px">{lab}</button>')
    return (f'<div role="tablist" style="display: flex; gap: 4px; padding: 4px; border-radius: 14px; background: var(--pk-card); border: 1px solid var(--pk-line)">'
            f'{"".join(btns)}</div>'), ("seg", key, len(labels), n_default)


def chips(key, labels, n_default=0):
    btns = []
    for i, lab in enumerate(labels):
        btns.append(f'<button type="button" onClick="{{{{set_{key}_{i}}}}}" style="height: 34px; padding: 0 14px; border-radius: 999px; '
                    f'border: 1px solid {{{{{key}_{i}_bd}}}}; background: {{{{{key}_{i}_bg}}}}; color: {{{{{key}_{i}_fg}}}}; font: 600 12px Inter, sans-serif; white-space: nowrap">{lab}</button>')
    return (f'<div style="display: flex; gap: 8px; flex-wrap: wrap">{"".join(btns)}</div>'), ("chip", key, len(labels), n_default)


def panel(key, i, content):
    return f'<sc-if value="{{{{{key}_{i}}}}}" hint-placeholder-val="{{{{ {"true" if i == 0 else "false"} }}}}">{content}</sc-if>'


def sheet(key, title, body, primary=None, primary_href=None, danger=False, cancel="Cancel"):
    """Bottom sheet / confirmation dialog shown when state key is 1. Open with onClick="{{set_<key>_1}}"."""
    kind = "danger" if danger else "primary"
    pb = button(primary, primary_href, kind) if primary else ""
    return (f'<sc-if value="{{{{{key}_1}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; inset: 0; background: rgba(0,0,0,0.55); display: flex; flex-direction: column; justify-content: flex-end; z-index: 5">'
            f'<div role="dialog" aria-label="{title}" style="background: var(--pk-bg); border-radius: 24px 24px 0 0; padding: 12px 20px 30px; display: flex; flex-direction: column; gap: 14px">'
            f'<div style="width: 40px; height: 5px; border-radius: 3px; background: var(--pk-fill); align-self: center"></div>'
            f'{h1(title, 22)}{body}<div style="display: flex; flex-direction: column; gap: 10px">{pb}'
            f'<button type="button" onClick="{{{{set_{key}_0}}}}" style="height: 50px; border-radius: 14px; border: 1px solid var(--pk-line); background: transparent; color: var(--pk-text); font: 600 15px Inter, sans-serif">{cancel}</button></div></div></div></sc-if>'), ("seg", key, 2, 0)


def open_btn(key, text, kind="primary", icon_name=None):
    styles = {"primary": "background: var(--pk-accent); color: var(--pk-on-accent); border: 0",
              "secondary": "background: transparent; color: var(--pk-text); border: 1px solid var(--pk-line)",
              "danger": "background: var(--pk-danger); color: var(--pk-bg); border: 0",
              "ghost": "background: transparent; color: var(--pk-accent-text); border: 0"}
    ic = icon(icon_name, 18) if icon_name else ""
    return (f'<button type="button" onClick="{{{{set_{key}_1}}}}" style="display: flex; align-items: center; justify-content: center; gap: 8px; height: 54px; '
            f'border-radius: 14px; {styles[kind]}; font: 700 16px Inter, sans-serif; width: 100%">{ic}{text}</button>')


def state_screen(icon_name, tone, title, text, extra=""):
    return ("\n".join(['<div style="flex: 1"></div>',
                       '<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 14px">',
                       hero(icon_name, tone, 80), h1(title, 26), p(text), '</div>', extra, '<div style="flex: 1"></div>']))


def skeleton(lines=3, h=14):
    return "".join(f'<div style="height: {h}px; width: {90 - i * 15}%; border-radius: 7px; background: var(--pk-fill)"></div>' for i in range(lines))


NAVS = {
    "athlete": [("Home", "home", "Home"), ("Search", "search", "Search"), ("Trips", "calendar", "MyTrips"), ("Inbox", "chat", "Conversations"), ("Profile", "user", "Profile")],
    "host": [("Today", "calendar", "HostHome"), ("Properties", "building", "Portfolio"), ("Inbox", "chat", "Conversations"), ("Earnings", "dollar", "HostEarnings"), ("Profile", "user", "Profile")],
    "team": [("Dashboard", "chart", "TeamDashboard"), ("Roster", "users", "TeamHousing"), ("Housing", "home", "TeamAssignments"), ("Budget", "dollar", "TeamBudget"), ("More", "dots", "TeamSettings")],
    "admin": [("Overview", "chart", "AdminDashboard"), ("Users", "users", "AdminUsers"), ("Queues", "inbox", "AdminQueues"), ("Money", "dollar", "AdminTransactions"), ("More", "dots", "AdminMore")],
}
ICON["Home"] = ICON["home"]


def tabbar(role, active):
    out = []
    for lab, ic, href in NAVS[role]:
        on = lab == active
        c = "var(--pk-accent-text)" if on else "var(--pk-muted)"
        icn = ic if ic in ICON else "home"
        out.append(f'<a href="{href}.dc.html" aria-current="{"page" if on else "false"}" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; min-height: 48px; font-size: 11px; font-weight: {"600" if on else "500"}; color: {c}">{icon(icn, 22, sw=1.8)}{lab}</a>')
    return (f'<nav aria-label="Main" style="display: grid; grid-template-columns: repeat({len(out)}, minmax(0, 1fr)); padding: 8px 8px 28px; '
            f'border-top: 1px solid var(--pk-divider); background: var(--pk-bar)">{"".join(out)}</nav>')


def _controls_js(controls, js_vals):
    return f"""const s = this.state || {{}};
    const v = {{}};
    const C = {json.dumps([list(c) for c in controls])};
    const on = (b) => b;
    for (const [kind, k, n, def] of C) {{
      const cur = s[k] ?? def;
      const max = kind === 'cal' ? n + 1 : n;
      for (let i = 0; i < max; i++) {{
        const sel = cur === i;
        v[k + '_' + i] = on(sel);
        v['set_' + k + '_' + i] = () => this.setState({{ [k]: i }});
        v[k + '_' + i + '_bg'] = sel ? 'var(--pk-accent)' : (kind === 'cal' ? 'transparent' : (kind === 'chip' ? 'var(--pk-card)' : 'transparent'));
        v[k + '_' + i + '_fg'] = sel ? 'var(--pk-on-accent)' : 'var(--pk-text)';
        v[k + '_' + i + '_bd'] = sel ? 'var(--pk-accent)' : 'var(--pk-line)';
      }}
    }}
    const extra = (() => {{ {js_vals} }})() || {{}};
    return Object.assign(v, extra);"""


def screen(title, body, nav=None, controls=(), js_vals="return {};", state=None, pad="56px 20px 24px", gap=14, overlay=""):
    """Full screen. body is a list or string. nav = (role, active) adds a bottom tab bar."""
    body = "\n".join(body) if isinstance(body, (list, tuple)) else body
    controls = [c for c in controls if c]
    if nav:
        inner = (f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: {pad}; display: flex; flex-direction: column; gap: {gap}px">\n{body}\n</div>\n'
                 f'{tabbar(*nav)}')
        root_pad, root_gap = "0", 0
    else:
        inner, root_pad, root_gap = body, pad, gap
    st = {}
    if state:
        st.update(state)
    ctor = f"  constructor(p) {{ super(p); this.state = {json.dumps(st)}; }}\n" if st else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}}a{{color:var(--pk-accent-text);text-decoration:none}}a:hover{{opacity:0.85}}</style>
</helmet>
<div style="{{{{vars}}}} position: relative; width: 390px; height: 844px; box-sizing: border-box; background: var(--pk-bg); color: var(--pk-text); font-family: Inter, system-ui, sans-serif; display: flex; flex-direction: column; padding: {root_pad}; gap: {root_gap}px; overflow: hidden">
{inner}
{overlay}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"theme":{{"editor":"enum","options":["Dark","Light"],"default":"Dark"}},"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
{ctor}{THEME_METHOD}
  pkVals() {{
    {_controls_js(controls, js_vals)}
  }}
}}
</script>
</body>
</html>
'''
